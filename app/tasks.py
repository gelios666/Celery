from app.celery_app import celery

from app.upscale import upscale_image_bytes

from app.redis_client import redis_client


@celery.task(bind=True)
def upscale_task(self, image_bytes):
    processed = upscale_image_bytes(
        image_bytes
    )

    redis_client.set(
        self.request.id,
        processed
    )

    return {
        "status": "SUCCESS"
    }