import os
import uuid


PROCESSED_DIR = "processed"

os.makedirs(PROCESSED_DIR, exist_ok=True)



def save_processed_file(data: bytes) -> str:
    filename = f"{uuid.uuid4()}.jpg"
    path = os.path.join(PROCESSED_DIR, filename)
    with open(path, "wb") as f:
        f.write(data)
    return filename