import uuid 
from pathlib import Path

def save_uploaded_file(uploaded_file):
    upload_dir = Path("data/uploads")
    upload_dir.mkdir(parents=True, exist_ok=True)
    file_extension = Path(uploaded_file.name).suffix.lower()
    unique_filename = f"{uuid.uuid4()}{file_extension}"
    saved_path = upload_dir / unique_filename
    saved_path.write_bytes(uploaded_file.getbuffer())
    return saved_path