Apply these SQL seeds to your Supabase / Postgres database.

1) Using psql (locally):
   psql $DATABASE_URL -f sql/init_ai_chat.sql

2) Using Supabase SQL Editor: Paste the contents of `sql/init_ai_chat.sql` and run.

Note: This file creates `ai_usage`, `chat_rooms`, and `chat_messages` tables.
If you prefer Alembic migrations, run `alembic init alembic` and create a migration that runs the same SQL in `upgrade()`.
