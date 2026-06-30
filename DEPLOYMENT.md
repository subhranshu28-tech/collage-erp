# Deploying College ERP — Step-by-Step Guide

This project is now production-ready: it uses environment-driven settings,
WhiteNoise for static files, gunicorn as the app server, and `dj-database-url`
so it can run on SQLite locally and Postgres in production.

Pick **one** of the two paths below. Render is the simplest free option;
Railway is just as easy if you prefer it.

---

## Option A — Deploy on Render (recommended, free tier available)

1. **Push the project to GitHub**
   ```bash
   cd erp_final
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/<you>/college-erp.git
   git push -u origin main
   ```

2. **Create a Postgres database**
   - On [render.com](https://render.com) → New → PostgreSQL → create it (free tier).
   - Copy the **Internal Database URL** it gives you.

3. **Create a Web Service**
   - New → Web Service → connect your GitHub repo.
   - Runtime: Python 3.
   - Build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput`
   - Start command: `gunicorn college_erp.wsgi:application`
   - Render will also run the `release:` line in the `Procfile` (`python manage.py migrate`) automatically before each deploy if you enable "Pre-Deploy Command" — or just run it manually once from the Render Shell tab the first time.

4. **Set environment variables** (Render dashboard → Environment):
   | Key | Value |
   |---|---|
   | `DJANGO_SECRET_KEY` | a long random string (generate with `python -c "import secrets; print(secrets.token_urlsafe(50))"`) |
   | `DJANGO_DEBUG` | `False` |
   | `DJANGO_ALLOWED_HOSTS` | `your-app-name.onrender.com` |
   | `DJANGO_CSRF_TRUSTED_ORIGINS` | `https://your-app-name.onrender.com` |
   | `DATABASE_URL` | the Postgres URL from step 2 |

5. **Deploy.** Render builds and starts the app. Visit the Render Shell tab and run:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

6. Visit `https://your-app-name.onrender.com/login/` — your reimagined login page should load with the aurora background and floating orbs.

---

## Option B — Deploy on Railway

1. Push to GitHub as in step 1 above.
2. On [railway.app](https://railway.app) → New Project → Deploy from GitHub repo.
3. Add a **PostgreSQL** plugin from the Railway dashboard — it auto-injects `DATABASE_URL`.
4. In the service's **Variables** tab add: `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=False`, `DJANGO_ALLOWED_HOSTS=<your-app>.up.railway.app`, `DJANGO_CSRF_TRUSTED_ORIGINS=https://<your-app>.up.railway.app`.
5. Railway auto-detects the `Procfile`, runs `release: python manage.py migrate`, then starts `web: gunicorn ...`.
6. Once live, open the Railway Shell and run `python manage.py createsuperuser`.

---

## Local production-style test (optional, before deploying)

```bash
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env              # edit values as needed
export $(cat .env | xargs)        # or use python-dotenv / django-environ
python manage.py migrate
python manage.py collectstatic --noinput
gunicorn college_erp.wsgi:application
```

Visit `http://127.0.0.1:8000`.

---

## What changed to make this deploy-ready

- `college_erp/settings.py`: `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, and `CSRF_TRUSTED_ORIGINS` now read from environment variables instead of being hardcoded; `DATABASES` uses `dj_database_url` (falls back to SQLite if `DATABASE_URL` isn't set); WhiteNoise middleware + compressed manifest static storage serve static files efficiently without a separate CDN; HTTPS/HSTS/secure-cookie settings auto-enable when `DEBUG=False`.
- `requirements.txt`: added `gunicorn`, `whitenoise`, `dj-database-url`, `psycopg2-binary`, `python-dotenv`.
- `Procfile`: defines the `release` (migrate) and `web` (gunicorn) processes that Render/Railway/Heroku-style platforms read automatically.
- `runtime.txt`: pins the Python version.
- `.env.example`: documents every environment variable the app needs.
- `.gitignore`: keeps `db.sqlite3`, `venv/`, `staticfiles/`, and `.env` out of version control.

## Notes on the UI/animation work

- `static/css/animations.css` and the new `static/js/effects.js` are loaded once from `base.html`, so every page that extends it (dashboard, students, attendance, exams, fees, notices, timetable, courses) automatically gets: an animated aurora background, 3D tilt + shine on every `.card`/`.stat-card`, morphing/conic-glow stat cards, magnetic buttons and nav links, a staggered character-by-character page title, and a cinematic full-screen transition on internal navigation.
- `templates/login.html` was rebuilt with its own floating-orb particle field (14 glowing orbs layered over the existing connecting-line canvas), an aurora backdrop, a animated gradient glow border around the sign-in card, a magnetic submit button, and a staggered typing headline.
- Everything respects `prefers-reduced-motion` and degrades gracefully — no animation will block functionality if JavaScript is slow to load.
