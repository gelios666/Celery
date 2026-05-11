import io



def test_upscale_route(client):
    data = {
        "file": (
            io.BytesIO(b"fake-image"),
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