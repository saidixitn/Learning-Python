# Accounts and the People board (Supabase)

The website is static (GitHub Pages), so sign-in and shared progress use [Supabase](https://supabase.com): a hosted Postgres database with built-in email and password accounts. The free plan is enough for a course.

**Status: set up.** The project `learning-python` (ref `wztnmqwrqbhiothqomhi`, region Mumbai `ap-south-1`) was created with the Supabase CLI. Its URL and publishable key are in `site_builder/auth_config.json`. The database password is in `.env.supabase`, which git ignores. Keep that file safe, and never commit it.

To change the database or sign-in settings later, edit the files here and push them with the CLI from the repo folder:

```bash
supabase db push        # applies new files in supabase/migrations/
supabase config push    # applies the [auth] settings in supabase/config.toml
```

The manual steps below are for setting up a fresh copy in a different Supabase account.

## What learners get

- **Sign in / Create account** (`/login/`): email and password, with "Forgot password?".
- **Saved progress**: "Mark day complete" saves to the account, so it follows the learner to any device. Days ticked before signing in are kept and merged in.
- **People board** (`/people/`): every learner's name, the page they are on now, days done out of 30, DSA topics done, and when they were last active. Only signed-in learners can see it. Emails are never shown.

## Set it up (about 10 minutes)

1. **Create a project.** Sign in at [supabase.com](https://supabase.com), press **New project**, pick a name and region, and save the database password somewhere safe.
2. **Create the table.** Open **SQL Editor > New query**, paste the files in [`migrations/`](migrations/), in order, and press **Run**. It creates `public.profiles`, its row-level security rules, and a trigger that makes a profile when someone signs up.
3. **Copy the URL and public key.** Open **Project Settings > API Keys** (or **Data API**). Copy the **Project URL** and the **publishable** key (`sb_publishable_...`). The older **anon** key also works.
   Never use the `service_role` or `sb_secret_...` key: the site sends this key to every browser, and the build refuses a secret key.
4. **Paste them into** `site_builder/auth_config.json`:

   ```json
   {
     "supabase_url": "https://YOUR-PROJECT.supabase.co",
     "supabase_key": "sb_publishable_..."
   }
   ```

   The publishable key is meant to be public. Row-level security in `migrations/` is what protects the data. You can also set `SUPABASE_URL` and `SUPABASE_KEY` as environment variables instead.
5. **Set the sign-in links.** In **Authentication > URL Configuration**, set **Site URL** to `https://saidixitn.github.io/Learning-Python/`. Under **Redirect URLs**, add `https://saidixitn.github.io/Learning-Python/login/` and, for local testing, `http://localhost:8000/login/`.
6. **Decide on email confirmation.** (This project has it **off**, set in `config.toml`.) In **Authentication > Sign In / Providers > Email**:
   - **Confirm email ON** (the default): new learners must click a link in their email before they can sign in. Supabase's built-in email service only sends a few emails per hour, so if many people join at once, add your own SMTP server under **Authentication > Emails > SMTP Settings**.
   - **Confirm email OFF**: learners are signed in as soon as they create an account. This is the easiest choice for a class.
7. **Rebuild and publish.** Run `python -m site_builder build --base /` to test locally, then push to `main`. GitHub Actions publishes the site.

## How it works

| Piece | Where |
|---|---|
| Table, security rules, sign-up trigger | `supabase/migrations/` |
| Sign-in settings (site URL, redirect URLs, password length, email confirmation) | `supabase/config.toml`, `[auth]` section |
| Sign in page, People page, header account menu | `site_builder/templates.py` (`login_page`, `people_page`, `layout`) |
| Sign in, sync and the board's logic | `site_builder/assets/account.js` |
| URL and key | `site_builder/auth_config.json`, or the `SUPABASE_URL` and `SUPABASE_KEY` environment variables |

- Progress is a list of ids, the same ones the site always used: `d01` to `d29` for days and `a01` to `a15` for DSA topics. It is stored in `profiles.done`.
- On lesson and practice pages, `profiles.last_path` and `last_title` record where the learner is, and `last_seen` records when they were last active.
- Visitors who have never signed in do not download the Supabase library. It loads only on the Sign in and People pages, or when a saved session exists.
- **Security:** signed-in users can read every profile, and can create or change only their own. Signed-out visitors can read nothing. Nobody can delete profiles through the API; deleting a user under **Authentication > Users** also removes their profile.
