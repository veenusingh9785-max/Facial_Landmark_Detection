import urllib.request
import os

# Create models folder
os.makedirs("models", exist_ok=True)

# Model URL
MODEL_URL = (
    "https://storage.googleapis.com/mediapipe-models/"
    "face_landmarker/face_landmarker/float16/1/"
    "face_landmarker.task"
)

# Model location
MODEL_PATH = "models/face_landmarker.task"


def download_model():

    if os.path.exists(MODEL_PATH):
        print("Model already exists!")
        return

    print("Downloading Face Landmarker Model...")

    urllib.request.urlretrieve(
        MODEL_URL,
        MODEL_PATH
    )

    print("Model downloaded successfully!")


if __name__ == "__main__":
    download_model()