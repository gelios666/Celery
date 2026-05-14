from flask import Blueprint
from flask import jsonify
from flask import request
from flask import Response

from celery.result import AsyncResult

from app.tasks import upscale_task
from app.redis_client import redis_client


bp = Blueprint("main", __name__)

ALLOWED_EXTENSIONS = {
    "jpg",
    "jpeg",
    "png",
    "webp"
}


def allowed_file(filename: str) -> bool:
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in ALLOWED_EXTENSIONS
    )


@bp.route("/upscale", methods=["POST"])
def upscale_route():
    if "image" not in request.files:
        return jsonify({
            "error": "image is required"
        }), 400

    file = request.files["image"]

    if file.filename == "":
        return jsonify({
            "error": "empty filename"
        }), 400

    if not allowed_file(file.filename):
        return jsonify({
            "error": "unsupported file format"
        }), 400

    image_bytes = file.read()

    task = upscale_task.delay(image_bytes)

    return jsonify({
        "task_id": task.id
    })


@bp.route("/tasks/<task_id>", methods=["GET"])
def task_status(task_id):
    task = AsyncResult(task_id)

    response = {
        "task_id": task_id,
        "status": task.status
    }

    if task.successful():
        response["result_url"] = (
            f"/processed/{task_id}"
        )

    return jsonify(response)


@bp.route("/processed/<task_id>", methods=["GET"])
def get_processed_image(task_id):
    image_bytes = redis_client.get(task_id)

    if image_bytes is None:
        return jsonify({
            "error": "file not found"
        }), 404

    return Response(
        image_bytes,
        mimetype="image/jpeg"
    )