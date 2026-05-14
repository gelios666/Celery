import io


def test_upscale_route(client):
    with open(
        "tests/assets/test.jpg",
        "rb"
    ) as f:

        data = {
            "image": (
                io.BytesIO(f.read()),
                "test.jpg"
            )
        }

        response = client.post(
            "/upscale",
            data=data,
            content_type="multipart/form-data"
        )

    assert response.status_code == 200

    json_data = response.get_json()

    assert "task_id" in json_data


def test_invalid_extension(client):
    data = {
        "image": (
            io.BytesIO(b"test"),
            "test.txt"
        )
    }

    response = client.post(
        "/upscale",
        data=data,
        content_type="multipart/form-data"
    )

    assert response.status_code == 400


def test_invalid_image(client):
    data = {
        "image": (
            io.BytesIO(b"not-image"),
            "test.jpg"
        )
    }

    response = client.post(
        "/upscale",
        data=data,
        content_type="multipart/form-data"
    )

    assert response.status_code in [400, 500]