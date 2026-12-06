"""
Django settings for calendar_project project.
"""

import os
from pathlib import Path
from urllib.parse import urlparse

from django.utils.translation import gettext_lazy as _

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.environ.get('SECRET_KEY', 'django-insecure-dev-key-change-in-production')

DEBUG = os.environ.get('DEBUG', '').strip().lower() in ('1', 'true', 'yes', 'on')

SITE_NAME = os.environ.get('SITE_NAME', 'Sports Club Calendar')
SITE_LOGO = os.environ.get('SITE_LOGO', '')
SITE_URL = os.environ.get('SITE_URL', '').rstrip('/')
SECRET_PATH = os.environ.get('SECRET_PATH', '').strip('/')

# Extra hostnames accepted besides the one in SITE_URL (e.g. a LAN IP or localhost).
EXTRA_ALLOWED_HOSTS = [
    host.strip() for host in os.environ.get('ALLOWED_HOSTS', '').split(',') if host.strip()
]

if SITE_URL:
    CSRF_TRUSTED_ORIGINS = [SITE_URL]
    ALLOWED_HOSTS = [urlparse(SITE_URL).hostname, *EXTRA_ALLOWED_HOSTS]
elif EXTRA_ALLOWED_HOSTS:
    CSRF_TRUSTED_ORIGINS = []
    ALLOWED_HOSTS = EXTRA_ALLOWED_HOSTS
else:
    CSRF_TRUSTED_ORIGINS = []
    ALLOWED_HOSTS = ['*']

NTFY_ALLOWED_HOSTS = os.environ.get('NTFY_ALLOWED_HOSTS', '')
GITHUB_URL = os.environ.get('GITHUB_URL', '')

INSTALLED_APPS = [
    'calendar_app',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'recurrence',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.locale.LocaleMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'calendar_app.middleware.AdminXFrameOptionsMiddleware',
]

ROOT_URLCONF = 'calendar_project.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'calendar_project.context_processors.site_settings',
            ],
        },
    },
]

WSGI_APPLICATION = 'calendar_project.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('POSTGRES_DB', 'calendar'),
        'USER': os.environ.get('POSTGRES_USER', 'calendar'),
        'PASSWORD': os.environ.get('POSTGRES_PASSWORD', 'calendar'),
        'HOST': os.environ.get('POSTGRES_HOST', 'db'),
        'PORT': os.environ.get('POSTGRES_PORT', '5432'),
    }
}

# Cache entries have to outlive the worker process. An in-memory cache is also
# private to each worker, so entries one worker stores or invalidates are
# invisible to the others. Postgres is already a dependency, so the shared cache
# table lives there rather than in a service of its own.
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.db.DatabaseCache',
        'LOCATION': 'django_cache',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

LANGUAGE_CODE = 'en-us'

LANGUAGES = [
    ('en', _('English')),
    ('de', _('German')),
]

LOCALE_PATHS = [
    BASE_DIR / 'locale',
]

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STORAGES = {
    'staticfiles': {
        'BACKEND': 'whitenoise.storage.CompressedManifestStaticFilesStorage',
    },
}

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

if SECRET_PATH:
    LOGIN_URL = f'/{SECRET_PATH}/admin/'
    CSRF_COOKIE_PATH = f'/{SECRET_PATH}/'
    SESSION_COOKIE_PATH = f'/{SECRET_PATH}/'
    LANGUAGE_COOKIE_PATH = f'/{SECRET_PATH}/'
else:
    LOGIN_URL = '/admin/'

# Without this, Django only logs to the console when DEBUG is on, so a rejected
# Host header (DisallowedHost, "Bad Request (400)") leaves no trace in the logs.
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {'class': 'logging.StreamHandler'},
    },
    'loggers': {
        'django.request': {'handlers': ['console'], 'level': 'WARNING', 'propagate': False},
        'django.security': {'handlers': ['console'], 'level': 'WARNING', 'propagate': False},
    },
}

if not DEBUG:
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_HSTS_SECONDS = 31536000
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True
    SECURE_HSTS_PRELOAD = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
