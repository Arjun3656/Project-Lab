from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import select, func, or_
from app.db import get_session, Course, User, Enrollment, CourseRating, Lesson
from app.schemas import CourseCreate, EnrollmentCreate, CourseRatingCreate, LessonCreate
from app.core.security import get_current_user, require_role
from typing import List, Optional
from datetime import datetime

def _model_to_dict(model):
    """Convert SQLModel instance to dictionary"""
    if hasattr(model, 'model_dump'):
        return model.model_dump()
    elif hasattr(model, 'dict'):
        # Fallback for older models without model_dump
        return model.dict()
    else:
        # Fallback: manual conversion using SQLModel's __dict__ or field names
        try:
            if hasattr(model, '__fields__'):
                return {k: getattr(model, k) for k in model.__fields__.keys() if hasattr(model, k)}
            else:
                # Use __dict__ but filter out SQLAlchemy internal attributes
                return {k: v for k, v in model.__dict__.items() if not k.startswith('_sa_')}
        except Exception:
            # Last resort: convert to JSON and back (if model supports it)
            try:
                import json
                return json.loads(model.json())
            except Exception:
                return {}

router = APIRouter(prefix="/courses", tags=["Courses"])

@router.post("/")
async def create_course(
    payload: CourseCreate,
    user=Depends(require_role("teacher")),
    session=Depends(get_session)
):
    """Create a new course"""
    try:
        course = Course(
            title=payload.title,
            description=payload.description,
            teacher_id=user.id,
            public=payload.public,
            category=payload.category,
            image_url=payload.image_url,
            price=payload.price or 0.0,
            duration_hours=payload.duration_hours,
            level=payload.level,
            published=payload.published
        )
        session.add(course)
        session.commit()
        session.refresh(course)
        return {"message": "Course created successfully", "course": course}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create course: {str(e)}")


@router.get("/")
async def list_courses(
    category: Optional[str] = None,
    level: Optional[str] = None,
    sort_by: str = Query("popular", pattern="^(popular|rating|newest|price)$"),
    search: Optional[str] = None,
    user=Depends(get_current_user),
    session=Depends(get_session)
):
    """List courses with filtering and sorting"""
    try:
        query = select(Course)
        
        # Role-based filtering
        if user.role == "teacher":
            # Teachers can see their own courses regardless of public status
            query = query.where(or_(Course.public == True, Course.teacher_id == user.id))
        else:
            # Students only see public and published courses
            query = query.where(Course.public == True, Course.published == True)
        
        # Apply filters
        if category:
            query = query.where(Course.category == category)
        if level:
            query = query.where(Course.level == level)
        if search:
            query = query.where(
                or_(
                    Course.title.contains(search),
                    Course.description.contains(search)
                )
            )
        
        # Apply sorting
        if sort_by == "popular":
            query = query.order_by(Course.enrollment_count.desc(), Course.rating.desc())
        elif sort_by == "rating":
            query = query.order_by(Course.rating.desc(), Course.enrollment_count.desc())
        elif sort_by == "newest":
            query = query.order_by(Course.created_at.desc())
        elif sort_by == "price":
            query = query.order_by(Course.price.asc())
        
        courses = session.exec(query).all()
        
        # Convert to dict and include teacher info
        result = []
        for course in courses:
            course_dict = _model_to_dict(course)
            # Get teacher info
            teacher = session.get(User, course.teacher_id)
            if teacher:
                course_dict['teacher_name'] = teacher.display_name or teacher.email
            result.append(course_dict)
        
        return {"courses": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch courses: {str(e)}")


@router.get("/popular")
async def get_popular_courses(
    limit: int = Query(10, ge=1, le=50),
    user=Depends(get_current_user),
    session=Depends(get_session)
):
    """Get popular courses sorted by enrollment count and rating"""
    try:
        query = select(Course).where(
            Course.public == True,
            Course.published == True
        ).order_by(
            Course.enrollment_count.desc(),
            Course.rating.desc()
        ).limit(limit)
        
        courses = session.exec(query).all()
        
        result = []
        for course in courses:
            course_dict = _model_to_dict(course)
            teacher = session.get(User, course.teacher_id)
            if teacher:
                course_dict['teacher_name'] = teacher.display_name or teacher.email
            result.append(course_dict)
        
        return {"courses": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch popular courses: {str(e)}")


@router.get("/{course_id}")
async def get_course(
    course_id: str,
    user=Depends(get_current_user),
    session=Depends(get_session)
):
    """Get a specific course by ID"""
    try:
        course = session.get(Course, course_id)
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")
        
        # Check access permissions
        if not course.public and course.teacher_id != user.id and user.role != "admin":
            raise HTTPException(status_code=403, detail="Access denied")
        
        course_dict = _model_to_dict(course)
        
        # Get teacher info
        teacher = session.get(User, course.teacher_id)
        if teacher:
            course_dict['teacher_name'] = teacher.display_name or teacher.email
        
        # Get enrollment status for current user
        if user.role == "student":
            enrollment = session.exec(
                select(Enrollment).where(
                    Enrollment.course_id == course_id,
                    Enrollment.student_id == user.id
                )
            ).first()
            course_dict['enrolled'] = enrollment is not None
            if enrollment:
                course_dict['progress'] = enrollment.progress_percentage
        else:
            course_dict['enrolled'] = False
        
        # Get ratings
        ratings = session.exec(
            select(CourseRating).where(CourseRating.course_id == course_id)
        ).all()
        course_dict['ratings_count'] = len(ratings)
        
        return {"course": course_dict}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch course: {str(e)}")


@router.post("/{course_id}/enroll")
async def enroll_in_course(
    course_id: str,
    user=Depends(require_role("student")),
    session=Depends(get_session)
):
    """Enroll a student in a course"""
    try:
        course = session.get(Course, course_id)
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")
        
        if not course.public or not course.published:
            raise HTTPException(status_code=403, detail="Course is not available for enrollment")
        
        # Check if already enrolled
        existing = session.exec(
            select(Enrollment).where(
                Enrollment.course_id == course_id,
                Enrollment.student_id == user.id
            )
        ).first()
        
        if existing:
            raise HTTPException(status_code=400, detail="Already enrolled in this course")
        
        # Create enrollment
        enrollment = Enrollment(
            course_id=course_id,
            student_id=user.id,
            progress_percentage=0.0,
            completed=False
        )
        session.add(enrollment)
        
        # Update course enrollment count
        course.enrollment_count += 1
        session.add(course)
        
        session.commit()
        session.refresh(enrollment)
        
        return {"message": "Successfully enrolled in course", "enrollment": enrollment}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to enroll: {str(e)}")


@router.get("/{course_id}/enrollments")
async def get_course_enrollments(
    course_id: str,
    user=Depends(get_current_user),
    session=Depends(get_session)
):
    """Get enrollments for a course (teacher/admin only)"""
    if user.role not in ["teacher", "admin"]:
        raise HTTPException(status_code=403, detail="Access denied")
    
    course = session.get(Course, course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    
    if course.teacher_id != user.id and user.role != "admin":
        raise HTTPException(status_code=403, detail="Access denied")
    
    enrollments = session.exec(
        select(Enrollment).where(Enrollment.course_id == course_id)
    ).all()
    
    return {"enrollments": [_model_to_dict(e) for e in enrollments]}


@router.get("/my/enrolled")
async def get_my_enrolled_courses(
    user=Depends(require_role("student")),
    session=Depends(get_session)
):
    """Get courses enrolled by the current student"""
    try:
        enrollments = session.exec(
            select(Enrollment).where(Enrollment.student_id == user.id)
        ).all()
        
        courses = []
        for enrollment in enrollments:
            course = session.get(Course, enrollment.course_id)
            if course:
                course_dict = _model_to_dict(course)
                course_dict['progress'] = enrollment.progress_percentage
                course_dict['completed'] = enrollment.completed
                course_dict['enrolled_at'] = enrollment.enrolled_at.isoformat()
                courses.append(course_dict)
        
        return {"courses": courses}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch enrolled courses: {str(e)}")


@router.post("/{course_id}/rate")
async def rate_course(
    course_id: str,
    payload: CourseRatingCreate,
    user=Depends(get_current_user),
    session=Depends(get_session)
):
    """Rate and review a course"""
    try:
        course = session.get(Course, course_id)
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")
        
        # Check if user is enrolled (only for students)
        if user.role == "student":
            enrollment = session.exec(
                select(Enrollment).where(
                    Enrollment.course_id == course_id,
                    Enrollment.student_id == user.id
                )
            ).first()
            
            if not enrollment:
                raise HTTPException(status_code=403, detail="Must be enrolled to rate")
        
        # Check if already rated
        existing = session.exec(
            select(CourseRating).where(
                CourseRating.course_id == course_id,
                CourseRating.user_id == user.id
            )
        ).first()
        
        if existing:
            # Update existing rating
            existing.rating = payload.rating
            existing.review = payload.review
            session.add(existing)
        else:
            # Create new rating
            rating = CourseRating(
                course_id=course_id,
                user_id=user.id,
                rating=payload.rating,
                review=payload.review
            )
            session.add(rating)
        
        # Recalculate course average rating
        ratings = session.exec(
            select(CourseRating).where(CourseRating.course_id == course_id)
        ).all()
        
        if ratings:
            avg_rating = sum(r.rating for r in ratings) / len(ratings)
            course.rating = round(avg_rating, 2)
            session.add(course)
        
        session.commit()
        return {"message": "Rating submitted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to submit rating: {str(e)}")


@router.get("/{course_id}/ratings")
async def get_course_ratings(
    course_id: str,
    session=Depends(get_session)
):
    """Get all ratings for a course"""
    try:
        ratings = session.exec(
            select(CourseRating).where(CourseRating.course_id == course_id)
        ).all()
        
        result = []
        for rating in ratings:
            rating_dict = _model_to_dict(rating)
            user = session.get(User, rating.user_id)
            if user:
                rating_dict['user_name'] = user.display_name or user.email
            result.append(rating_dict)
        
        return {"ratings": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch ratings: {str(e)}")


@router.post("/{course_id}/lessons")
async def create_lesson(
    course_id: str,
    payload: LessonCreate,
    user=Depends(require_role("teacher")),
    session=Depends(get_session)
):
    """Create a lesson for a course"""
    try:
        course = session.get(Course, course_id)
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")
        
        if course.teacher_id != user.id and user.role != "admin":
            raise HTTPException(status_code=403, detail="Access denied")
        
        lesson = Lesson(
            course_id=course_id,
            title=payload.title,
            description=payload.description,
            content=payload.content,
            video_url=payload.video_url,
            duration_minutes=payload.duration_minutes,
            order_index=payload.order_index,
            is_preview=payload.is_preview
        )
        session.add(lesson)
        session.commit()
        session.refresh(lesson)
        
        return {"message": "Lesson created successfully", "lesson": lesson}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create lesson: {str(e)}")


@router.get("/{course_id}/lessons")
async def get_course_lessons(
    course_id: str,
    user=Depends(get_current_user),
    session=Depends(get_session)
):
    """Get all lessons for a course"""
    try:
        course = session.get(Course, course_id)
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")
        
        # Check access
        is_enrolled = False
        if user.role == "student":
            enrollment = session.exec(
                select(Enrollment).where(
                    Enrollment.course_id == course_id,
                    Enrollment.student_id == user.id
                )
            ).first()
            is_enrolled = enrollment is not None
        
        can_access = (
            course.teacher_id == user.id or
            user.role == "admin" or
            (is_enrolled and course.published) or
            course.public
        )
        
        if not can_access:
            raise HTTPException(status_code=403, detail="Access denied")
        
        lessons = session.exec(
            select(Lesson).where(Lesson.course_id == course_id)
            .order_by(Lesson.order_index)
        ).all()
        
        return {"lessons": [_model_to_dict(l) for l in lessons]}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch lessons: {str(e)}")
