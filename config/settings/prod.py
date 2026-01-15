from .base import *

DEBUG = True

CORS_ORIGIN_ALLOW_ALL = True
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",  # Agrega aquí los orígenes permitidos
    "https://cards-operator-front.vercel.app",
]

# SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = False

ALLOWED_HOSTS = [
    "localhost",
    "127.0.0.1",
    "34.227.122.139",
    "24.144.83.230",
    "back.capacitaciones.com",
    "www.back.capacitaciones.com",
]
SESSION_ENGINE = "django.contrib.sessions.backends.signed_cookies"

CSRF_TRUSTED_ORIGINS = [
    "https://*.cards-operator-front.site",
    "http://*.127.0.0.1",
    "http://*.24.144.83.230",
    "http://*.34.227.122.139",
    "https://back.capacitaciones.com/",
]
SESSION_ENGINE = "django.contrib.sessions.backends.signed_cookies"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": env("DB_NAME"),
        "USER": env("DB_USER"),
        "PASSWORD": env("DB_PASSWORD"),
        "HOST": env("DB_HOST"),
        "PORT": env("DB_PORT"),
    }
}
MIDDLEWARE.insert(1, "whitenoise.middleware.WhiteNoiseMiddleware")

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

STORAGES = {
    "default": {
        "BACKEND": "storages.backends.s3boto3.S3Boto3Storage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}

# AWS_S3_ACCESS_KEY_ID = env('AWS_ACCESS_KEY_ID')
# AWS_S3_SECRET_ACCESS_KEY = env('AWS_SECRET_KEY_ID')
AWS_STORAGE_BUCKET_NAME = env("AWS_STORAGE_BUCKET_NAME")
AWS_QUERYSTRING_EXPIRE = 3600 * 24

# AWS_SES_REGION_NAME = env('AWS_REGION')
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
# AWS_SES_REGION_ENDPOINT = 'email.us-east-1.amazonaws.com'
# AWS_ACCESS_KEY_ID  = env('AWS_ACCESS_KEY_ID')
# AWS_SECRET_ACCESS_KEY = env('AWS_SECRET_KEY_ID')
# USE_SES_V2 = True
