-- SQL seed for ai_usage and chat tables (suitable for Supabase/Postgres)

CREATE TABLE IF NOT EXISTS ai_usage (
  id bigserial PRIMARY KEY,
  user_id uuid NOT NULL,
  api text NOT NULL,
  tokens integer NOT NULL DEFAULT 0,
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS ai_usage_user_created_idx ON ai_usage (user_id, created_at);

CREATE TABLE IF NOT EXISTS chat_rooms (
  id bigserial PRIMARY KEY,
  title text NOT NULL,
  course_id uuid,
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS chat_messages (
  id bigserial PRIMARY KEY,
  room_id bigint REFERENCES chat_rooms(id) ON DELETE CASCADE,
  sender_id uuid,
  content text NOT NULL,
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS chat_messages_room_idx ON chat_messages (room_id, created_at);
