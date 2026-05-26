# =============================================================
# settings.py
# Django's master configuration file.
#
# IMPORTANT:
# - SECRET_KEY must be changed before deploying to production.
# - DEBUG = False must be set in production.
# - Update DATABASES to use PostgreSQL or MySQL in production.
# =============================================================

import os
from pathlib import Path

# The base directory — the folder containing this settings.py
BASE_DIR = Path(__file__).resolve().parent.parent


# ── Security ──────────────────────────────────────────────────
# SECURITY WARNING: change this to a real random key in production!
# You can generate one at: https://djecrety.ir/
SECRET_KEY = "django-insecure-iipms-change-this-key-before-deployment-2026"

# SECURITY WARNING: set to False in production!
DEBUG = True

# In production, replace "*" with your actual domain name
ALLOWED_HOSTS = ["*"]


# ── Installed Apps ────────────────────────────────────────────
# Django apps that are active in this project.
INSTALLED_APPS = [
    "django.contrib.admin",        # the built-in admin panel at /admin/
    "django.contrib.auth",         # user accounts, login, logout
    "django.contrib.contenttypes", # needed by auth
    "django.contrib.sessions",     # stores login sessions
    "django.contrib.messages",     # flash messages (success/error boxes)
    "django.contrib.staticfiles",  # serves CSS, images etc.

    # Our application
    "iipms_app",
]


# ── Middleware ────────────────────────────────────────────────
# Each middleware processes every request/response.
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",          # prevents CSRF attacks
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]


# ── URL Configuration ─────────────────────────────────────────
ROOT_URLCONF = "iipms_project.urls"


# ── Templates ─────────────────────────────────────────────────
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],   # look for templates in the top-level templates/ folder
        "APP_DIRS": True,                   # also look in each app's templates/ folder
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]


# ── WSGI ──────────────────────────────────────────────────────
WSGI_APPLICATION = "iipms_project.wsgi.application"


# ── Database ──────────────────────────────────────────────────
# SQLite is used during development — no setup needed.
# For production, switch to PostgreSQL or MySQL (see comment below).
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME":   BASE_DIR / "db.sqlite3",
    }
}

# ── PostgreSQL Example (for production) ───────────────────────
# DATABASES = {
#     "default": {
#         "ENGINE":   "django.db.backends.postgresql",
#         "NAME":     "iipms_db",
#         "USER":     "iipms_user",
#         "PASSWORD": "your_password",
#         "HOST":     "localhost",
#         "PORT":     "5432",
#     }
# }


# ── Custom User Model ─────────────────────────────────────────
# We use our own User model (in models.py) instead of Django's default.
# This MUST be set before running the first migration.
AUTH_USER_MODEL = "iipms_app.User"


# ── Password Validation ───────────────────────────────────────
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
     "OPTIONS": {"min_length": 6}},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
]


# ── Login / Logout URLs ───────────────────────────────────────
# Django redirects to these when @login_required fails
LOGIN_URL          = "/login/"
LOGIN_REDIRECT_URL = "/"   # handled by redirect_to_dashboard in views.py
LOGOUT_REDIRECT_URL = "/"


# ── Internationalisation ──────────────────────────────────────
LANGUAGE_CODE = "en-au"
TIME_ZONE     = "Australia/Sydney"
USE_I18N      = True
USE_TZ        = True


# ── Static Files (CSS, JavaScript, images) ────────────────────
STATIC_URL  = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]   # where to look during development
STATIC_ROOT = BASE_DIR / "staticfiles"     # where collectstatic puts files for production


# ── Media Files (uploaded photos, CVs) ───────────────────────
MEDIA_URL  = "/media/"
MEDIA_ROOT = BASE_DIR / "media"            # all uploaded files go here


# ── Default Auto Field ────────────────────────────────────────
# Every model gets an automatic "id" integer primary key
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


# ── Email Configuration ───────────────────────────────────────
# For development: print emails to the terminal instead of sending them
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

# For production: use a real SMTP server
# EMAIL_BACKEND    = "django.core.mail.backends.smtp.EmailBackend"
# EMAIL_HOST       = "smtp.gmail.com"
# EMAIL_PORT       = 587
# EMAIL_USE_TLS    = True
# EMAIL_HOST_USER  = "your@email.com"
# EMAIL_HOST_PASSWORD = "your_password"
# DEFAULT_FROM_EMAIL  = "IIPMS <noreply@iipms.edu.au>"

DEFAULT_FROM_EMAIL = "noreply@iipms.edu.au"


# ── Celery Configuration (for background tasks / email reminders) ─
# Requires: pip install celery redis
# Requires a running Redis server on port 6379
#
# CELERY_BROKER_URL        = "redis://localhost:6379/0"
# CELERY_RESULT_BACKEND    = "redis://localhost:6379/0"
# CELERY_ACCEPT_CONTENT    = ["json"]
# CELERY_TASK_SERIALIZER   = "json"
# CELERY_RESULT_SERIALIZER = "json"
# CELERY_TIMEZONE          = "Australia/Sydney"


# ── Message Tags ──────────────────────────────────────────────
# Maps Django's message levels to Bootstrap CSS classes
from django.contrib.messages import constants as messages_constants
MESSAGE_TAGS = {
    messages_constants.DEBUG:   "secondary",
    messages_constants.INFO:    "info",
    messages_constants.SUCCESS: "success",
    messages_constants.WARNING: "warning",
    messages_constants.ERROR:   "danger",
}
