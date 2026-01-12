-- Supabase Schema for AI Education Platform
-- This script creates all necessary tables for the education platform

-- Users table
CREATE TABLE IF NOT EXISTS users (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    email TEXT UNIQUE NOT NULL,
    hashed_password TEXT NOT NULL,
    display_name TEXT,
    role TEXT DEFAULT 'student' CHECK (role IN ('student', 'teacher', 'admin')),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Courses table
CREATE TABLE IF NOT EXISTS courses (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    title TEXT NOT NULL,
    description TEXT,
    teacher_id UUID REFERENCES users(id) ON DELETE CASCADE,
    public BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Resources table
CREATE TABLE IF NOT EXISTS resources (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    title TEXT NOT NULL,
    description TEXT,
    storage_path TEXT,
    resource_type TEXT,
    visibility TEXT DEFAULT 'public' CHECK (visibility IN ('public', 'private', 'course')),
    uploaded_by UUID REFERENCES users(id) ON DELETE SET NULL,
    course_id UUID REFERENCES courses(id) ON DELETE CASCADE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Chat Rooms table
CREATE TABLE IF NOT EXISTS chat_rooms (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    title TEXT,
    course_id UUID REFERENCES courses(id) ON DELETE CASCADE,
    is_course_room BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Messages table
CREATE TABLE IF NOT EXISTS messages (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    room_id UUID REFERENCES chat_rooms(id) ON DELETE CASCADE,
    sender_id UUID REFERENCES users(id) ON DELETE CASCADE,
    content TEXT NOT NULL,
    meta JSONB DEFAULT '{}',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Meetings table
CREATE TABLE IF NOT EXISTS meetings (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    course_id UUID REFERENCES courses(id) ON DELETE CASCADE,
    title TEXT,
    jitsi_room TEXT UNIQUE NOT NULL,
    scheduled_at TIMESTAMP WITH TIME ZONE,
    created_by UUID REFERENCES users(id) ON DELETE SET NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- AI Usage tracking table
CREATE TABLE IF NOT EXISTS ai_usage (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    period_start DATE DEFAULT CURRENT_DATE,
    usage_count INTEGER DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    UNIQUE(user_id, period_start)
);

-- AI Requests table for detailed tracking
CREATE TABLE IF NOT EXISTS ai_requests (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    prompt TEXT,
    response_meta JSONB DEFAULT '{}',
    tokens_used INTEGER DEFAULT 0,
    cost_estimate DECIMAL(10,4) DEFAULT 0.0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Course Enrollments table (for student-course relationships)
CREATE TABLE IF NOT EXISTS course_enrollments (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    student_id UUID REFERENCES users(id) ON DELETE CASCADE,
    course_id UUID REFERENCES courses(id) ON DELETE CASCADE,
    enrolled_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    UNIQUE(student_id, course_id)
);

-- Create indexes for better performance
CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
CREATE INDEX IF NOT EXISTS idx_courses_teacher_id ON courses(teacher_id);
CREATE INDEX IF NOT EXISTS idx_courses_public ON courses(public);
CREATE INDEX IF NOT EXISTS idx_resources_uploaded_by ON resources(uploaded_by);
CREATE INDEX IF NOT EXISTS idx_resources_course_id ON resources(course_id);
CREATE INDEX IF NOT EXISTS idx_resources_visibility ON resources(visibility);
CREATE INDEX IF NOT EXISTS idx_chat_rooms_course_id ON chat_rooms(course_id);
CREATE INDEX IF NOT EXISTS idx_messages_room_id ON messages(room_id);
CREATE INDEX IF NOT EXISTS idx_messages_sender_id ON messages(sender_id);
CREATE INDEX IF NOT EXISTS idx_messages_created_at ON messages(created_at);
CREATE INDEX IF NOT EXISTS idx_meetings_course_id ON meetings(course_id);
CREATE INDEX IF NOT EXISTS idx_meetings_scheduled_at ON meetings(scheduled_at);
CREATE INDEX IF NOT EXISTS idx_ai_requests_user_id ON ai_requests(user_id);
CREATE INDEX IF NOT EXISTS idx_ai_requests_created_at ON ai_requests(created_at);
CREATE INDEX IF NOT EXISTS idx_ai_usage_user_id ON ai_usage(user_id);
CREATE INDEX IF NOT EXISTS idx_ai_usage_period_start ON ai_usage(period_start);
CREATE INDEX IF NOT EXISTS idx_course_enrollments_student_id ON course_enrollments(student_id);
CREATE INDEX IF NOT EXISTS idx_course_enrollments_course_id ON course_enrollments(course_id);

-- Row Level Security (RLS) policies
-- Enable RLS on all tables
ALTER TABLE users ENABLE ROW LEVEL SECURITY;
ALTER TABLE courses ENABLE ROW LEVEL SECURITY;
ALTER TABLE resources ENABLE ROW LEVEL SECURITY;
ALTER TABLE chat_rooms ENABLE ROW LEVEL SECURITY;
ALTER TABLE messages ENABLE ROW LEVEL SECURITY;
ALTER TABLE meetings ENABLE ROW LEVEL SECURITY;
ALTER TABLE ai_usage ENABLE ROW LEVEL SECURITY;
ALTER TABLE ai_requests ENABLE ROW LEVEL SECURITY;
ALTER TABLE course_enrollments ENABLE ROW LEVEL SECURITY;

-- Users policies
CREATE POLICY "Users can view public profiles" ON users FOR SELECT USING (true);
CREATE POLICY "Users can update own profile" ON users FOR UPDATE USING (auth.uid() = id);

-- Courses policies
CREATE POLICY "Public courses are viewable" ON courses FOR SELECT USING (public = true);
CREATE POLICY "Teachers can view own courses" ON courses FOR SELECT USING (teacher_id = auth.uid());
CREATE POLICY "Teachers can create courses" ON courses FOR INSERT WITH CHECK (teacher_id = auth.uid());
CREATE POLICY "Teachers can update own courses" ON courses FOR UPDATE USING (teacher_id = auth.uid());

-- Resources policies
CREATE POLICY "Public resources are viewable" ON resources FOR SELECT USING (visibility = 'public');
CREATE POLICY "Course resources viewable by enrolled students" ON resources FOR SELECT USING (
    visibility = 'course' AND course_id IN (
        SELECT course_id FROM course_enrollments WHERE student_id = auth.uid()
    )
);
CREATE POLICY "Users can view own resources" ON resources FOR SELECT USING (uploaded_by = auth.uid());
CREATE POLICY "Users can create resources" ON resources FOR INSERT WITH CHECK (uploaded_by = auth.uid());
CREATE POLICY "Users can update own resources" ON resources FOR UPDATE USING (uploaded_by = auth.uid());

-- Chat rooms policies
CREATE POLICY "Course rooms viewable by enrolled students" ON chat_rooms FOR SELECT USING (
    is_course_room = true AND course_id IN (
        SELECT course_id FROM course_enrollments WHERE student_id = auth.uid()
    )
);
CREATE POLICY "Teachers can view course rooms" ON chat_rooms FOR SELECT USING (
    is_course_room = true AND course_id IN (
        SELECT id FROM courses WHERE teacher_id = auth.uid()
    )
);
CREATE POLICY "Teachers can create course rooms" ON chat_rooms FOR INSERT WITH CHECK (
    is_course_room = true AND course_id IN (
        SELECT id FROM courses WHERE teacher_id = auth.uid()
    )
);

-- Messages policies
CREATE POLICY "Messages viewable by room participants" ON messages FOR SELECT USING (
    room_id IN (
        SELECT id FROM chat_rooms WHERE 
            is_course_room = true AND course_id IN (
                SELECT course_id FROM course_enrollments WHERE student_id = auth.uid()
            )
    ) OR room_id IN (
        SELECT id FROM chat_rooms WHERE 
            is_course_room = true AND course_id IN (
                SELECT id FROM courses WHERE teacher_id = auth.uid()
            )
    )
);
CREATE POLICY "Users can send messages to accessible rooms" ON messages FOR INSERT WITH CHECK (
    sender_id = auth.uid() AND room_id IN (
        SELECT id FROM chat_rooms WHERE 
            is_course_room = true AND course_id IN (
                SELECT course_id FROM course_enrollments WHERE student_id = auth.uid()
            )
    ) OR room_id IN (
        SELECT id FROM chat_rooms WHERE 
            is_course_room = true AND course_id IN (
                SELECT id FROM courses WHERE teacher_id = auth.uid()
            )
    )
);

-- Meetings policies
CREATE POLICY "Course meetings viewable by enrolled students" ON meetings FOR SELECT USING (
    course_id IN (
        SELECT course_id FROM course_enrollments WHERE student_id = auth.uid()
    )
);
CREATE POLICY "Teachers can view course meetings" ON meetings FOR SELECT USING (
    course_id IN (
        SELECT id FROM courses WHERE teacher_id = auth.uid()
    )
);
CREATE POLICY "Teachers can create course meetings" ON meetings FOR INSERT WITH CHECK (
    course_id IN (
        SELECT id FROM courses WHERE teacher_id = auth.uid()
    ) AND created_by = auth.uid()
);

-- AI usage policies
CREATE POLICY "Users can view own AI usage" ON ai_usage FOR SELECT USING (user_id = auth.uid());
CREATE POLICY "Users can create own AI usage records" ON ai_usage FOR INSERT WITH CHECK (user_id = auth.uid());
CREATE POLICY "Users can update own AI usage" ON ai_usage FOR UPDATE USING (user_id = auth.uid());

-- AI requests policies
CREATE POLICY "Users can view own AI requests" ON ai_requests FOR SELECT USING (user_id = auth.uid());
CREATE POLICY "Users can create own AI requests" ON ai_requests FOR INSERT WITH CHECK (user_id = auth.uid());

-- Course enrollments policies
CREATE POLICY "Students can view own enrollments" ON course_enrollments FOR SELECT USING (student_id = auth.uid());
CREATE POLICY "Students can enroll in public courses" ON course_enrollments FOR INSERT WITH CHECK (
    student_id = auth.uid() AND course_id IN (
        SELECT id FROM courses WHERE public = true
    )
);
CREATE POLICY "Teachers can view enrollments for own courses" ON course_enrollments FOR SELECT USING (
    course_id IN (
        SELECT id FROM courses WHERE teacher_id = auth.uid()
    )
);