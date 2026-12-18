-- Signed-in learners need table privileges as well as the row-level security policies.
-- (Newer Supabase projects do not grant these on new tables automatically.)
grant select, insert, update on public.profiles to authenticated;
