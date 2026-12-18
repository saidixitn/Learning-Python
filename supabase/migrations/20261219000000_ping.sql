-- A tiny public function for the "Keep Supabase awake" GitHub workflow.
-- It reads nothing from any table: it only returns the database clock,
-- which counts as database activity so the free project is not paused.
create or replace function public.ping()
returns timestamptz
language sql
stable
security invoker
set search_path = ''
as $$ select now() $$;

revoke all on function public.ping() from public;
grant execute on function public.ping() to anon, authenticated;
