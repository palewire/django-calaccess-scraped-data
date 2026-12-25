"""Django settings for the test suite.

The tests use an in-memory SQLite database. Set ``CALACCESS_TEST_DATABASE=postgresql``
to run them against a local PostgreSQL server instead (the database the example
project uses). ``CALACCESS_TEST_DB_HOST`` and ``CALACCESS_TEST_DB_PORT`` change where
it connects.
"""

import os

SECRET_KEY = "calaccess-scraped-tests"

if os.environ.get("CALACCESS_TEST_DATABASE") == "postgresql":
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql_psycopg2",
            "NAME": "calaccess_scraped",
            "USER": "postgres",
            "PASSWORD": "postgres",
            "HOST": os.environ.get("CALACCESS_TEST_DB_HOST", "localhost"),
            "PORT": os.environ.get("CALACCESS_TEST_DB_PORT", "5432"),
        }
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": ":memory:",
        }
    }
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "calaccess_scraped",
]
MIDDLEWARE = [
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
]
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ]
        },
    }
]
USE_TZ = True
