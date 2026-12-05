
import os
from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv
from pathlib import Path

location = Path(__file__).resolve().parent
project_root = location

# Load environment variables from project directory
load_dotenv(location / ".env")

ACCOUNT_KEY = os.getenv("ACCOUNT_KEY")

# Check environment variable
print("Account key loaded:", ACCOUNT_KEY is not None)
print("Account key length:", len(ACCOUNT_KEY) if ACCOUNT_KEY else 0)

ACCOUNT_NAME = "urbancityst"
CONTAINER_NAME = "bronze"

LOCAL_FILE_PATH = project_root / "data" / "urban.csv"
BLOB_NAME = "urban.csv"


def upload_data():

    if not ACCOUNT_KEY:
        print("ERROR: ACCOUNT_KEY was not found in .env")
        return

    try:
        blob_service = BlobServiceClient(
            account_url=f"https://{ACCOUNT_NAME}.blob.core.windows.net",
            credential=ACCOUNT_KEY
        )

        blob_client = blob_service.get_blob_client(
            container=CONTAINER_NAME,
            blob=BLOB_NAME
        )

        print(f"Starting file upload from {LOCAL_FILE_PATH}")

        with open(LOCAL_FILE_PATH, "rb") as data:
            blob_client.upload_blob(
                data,
                overwrite=True,
                max_concurrency=4
            )

        print(f"Upload successful. File loaded to {CONTAINER_NAME}")

    except Exception as e:
        print("Upload failed:", e)


if __name__ == "__main__":
    upload_data()
