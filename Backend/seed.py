from app.db import create_db_and_tables, engine
from sqlmodel import Session, select
from app.models import User, Course
from app.auth import get_password_hash

if __name__ == '__main__':
    create_db_and_tables()
    with Session(engine) as session:
        # Create teacher user
        teacher = session.exec(select(User).where(User.email == 'teacher@example.com')).first()
        if not teacher:
            teacher = User(
                email='teacher@example.com',
                hashed_password=get_password_hash('password'),
                display_name='Demo Teacher',
                role='teacher'
            )
            session.add(teacher)
            session.commit()
            session.refresh(teacher)
            print('Created teacher user: teacher@example.com / password')
        else:
            print('Teacher user already exists')
        
        # Create sample courses
        sample_courses = [
            {
                'title': 'Machine Learning A-Z: Hands-On Python',
                'description': 'Master Machine Learning on Python & R. Have a great intuition of many Machine Learning models.',
                'category': 'AI / ML',
                'level': 'Beginner',
                'price': 49.99,
                'duration_hours': 42.5,
                'image_url': 'https://images.unsplash.com/photo-1555949963-ff9fe0c870eb?q=80&w=2940&auto=format&fit=crop',
                'published': True,
            },
            {
                'title': 'Complete JEE Main Physics Bootcamp',
                'description': 'Comprehensive physics course for JEE Main aspirants covering all key concepts.',
                'category': 'Physics',
                'level': 'Advanced',
                'price': 39.99,
                'duration_hours': 60.25,
                'image_url': 'https://images.unsplash.com/photo-1632571401005-458e9d244591?q=80&w=2942&auto=format&fit=crop',
                'published': True,
            },
            {
                'title': 'Organic Chemistry Masterclass',
                'description': 'Master Organic Chemistry with this in-depth course. Perfect for college students.',
                'category': 'Chemistry',
                'level': 'Intermediate',
                'price': 34.99,
                'duration_hours': 28.75,
                'image_url': 'https://images.unsplash.com/photo-1532094349884-543bc11b234d?q=80&w=2940&auto=format&fit=crop',
                'published': True,
            },
            {
                'title': 'Flutter & Dart: The Complete Guide',
                'description': 'Learn Flutter development from scratch. Build beautiful cross-platform apps.',
                'category': 'Computer Science',
                'level': 'Beginner',
                'price': 44.99,
                'duration_hours': 35.17,
                'image_url': 'https://images.unsplash.com/photo-1617042375876-a72e3c892672?q=80&w=2946&auto=format&fit=crop',
                'published': True,
            },
            {
                'title': 'Mathematics for Machine Learning',
                'description': 'Essential mathematics concepts for understanding and implementing machine learning algorithms.',
                'category': 'Mathematics',
                'level': 'Intermediate',
                'price': 29.99,
                'duration_hours': 18.33,
                'image_url': 'https://images.unsplash.com/photo-1509228468518-180dd4864904?q=80&w=2940&auto=format&fit=crop',
                'published': True,
            },
        ]
        
        for course_data in sample_courses:
            existing = session.exec(
                select(Course).where(Course.title == course_data['title'])
            ).first()
            if not existing:
                course = Course(
                    title=course_data['title'],
                    description=course_data['description'],
                    teacher_id=str(teacher.id),
                    category=course_data['category'],
                    level=course_data['level'],
                    price=course_data['price'],
                    duration_hours=course_data['duration_hours'],
                    image_url=course_data['image_url'],
                    published=course_data['published'],
                    public=True,
                )
                session.add(course)
                print(f"Created course: {course_data['title']}")
        
        session.commit()
        print('Seed data created successfully!')