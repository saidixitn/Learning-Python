-- Learning Python: accounts, saved progress and the People board.
-- Run this once in the Supabase dashboard: SQL Editor > New query > paste > Run.
-- It is safe to run again: every statement replaces what it creates.

-- One row per learner. Emails stay private in auth.users; only the display name is shared.
create table if not exists public.profiles (
  id           uuid primary key references auth.users (id) on delete cascade,
  display_name text not null check (char_length(display_name) between 1 and 40),
  done         text[] not null default '{}'
               check (coalesce(array_length(done, 1), 0) <= 60),   -- d01-d29 days, a01-a15 DSA topics
  last_path    text check (char_length(last_path) <= 200),           -- the page they are on now
  last_title   text check (char_length(last_title) <= 200),
  last_seen    timestamptz not null default now(),
  created_at   timestamptz not null default now()
);

alter table public.profiles enable row level security;

-- Signed-in learners can see everyone's progress (the People board). Signed-out visitors see nothing.
drop policy if exists "Signed-in users can read profiles" on public.profiles;
create policy "Signed-in users can read profiles" on public.profiles
  for select to authenticated using (true);

-- Each learner can only create and change their own row.
drop policy if exists "Users insert their own profile" on public.profiles;
create policy "Users insert their own profile" on public.profiles
  for insert to authenticated with check ((select auth.uid()) = id);

drop policy if exists "Users update their own profile" on public.profiles;
create policy "Users update their own profile" on public.profiles
  for update to authenticated using ((select auth.uid()) = id) with check ((select auth.uid()) = id);

-- Nobody deletes rows through the API; deleting the auth user removes the profile (on delete cascade).
revoke delete, truncate on public.profiles from anon, authenticated;
revoke all on public.profiles from anon;

-- Create the profile as soon as someone signs up, using the name they typed.
create or replace function public.handle_new_user()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
begin
  insert into public.profiles (id, display_name)
  values (
    new.id,
    left(coalesce(nullif(trim(new.raw_user_meta_data ->> 'display_name'), ''), split_part(new.email, '@', 1)), 40)
  )
  on conflict (id) do nothing;
  return new;
end;
$$;

drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created
  after insert on auth.users
  for each row execute function public.handle_new_user();

create index if not exists profiles_last_seen_idx on public.profiles (last_seen desc);
