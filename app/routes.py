from flask import Blueprint
from flask import jsonify
from flask import request
from flask import send_from_directory

from celery.result import AsyncResult

from tasks import upscale_task


bp = Blueprint("main", __name__)


@bp.route("/upscale", methods=["POST"])
def upscale_route():
    if "file" not in request.files:
        return jsonify({"error": "file is required"}), 400

    file = request.files["file"]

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
        response["file"] = (
            f"/processed/{task.result['file']}"
        )

    return jsonify(response)


@bp.route("/processed/<filename>", methods=["GET"])
def processed_file(filename):
    return send_from_directory(
        "processed",
        filename
    )