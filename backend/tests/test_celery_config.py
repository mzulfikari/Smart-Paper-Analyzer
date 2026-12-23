from django.conf import settings
from django.test import SimpleTestCase

from config.celery import app


class CeleryConfigurationTests(SimpleTestCase):
    def test_broker_uses_configured_redis_url(self):
        self.assertEqual(app.conf.broker_url, settings.CELERY_BROKER_URL)
        self.assertTrue(settings.CELERY_BROKER_URL.startswith("redis://"))

    def test_result_backend_uses_configured_redis_url(self):
        self.assertEqual(app.conf.result_backend, settings.CELERY_RESULT_BACKEND)
        self.assertTrue(settings.CELERY_RESULT_BACKEND.startswith("redis://"))
