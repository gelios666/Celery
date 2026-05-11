from celery_app import celery
from upscale import upscale_image_bytes
from storage import save_processed_file


@celery.task(bind=True)
def upscale_task(self, image_bytes):
    processed = upscale_image_bytes(image_bytes)
    filename = save_processed_file(processed)
    return {
        "status": "SUCCESS",
        "file": filename
    }