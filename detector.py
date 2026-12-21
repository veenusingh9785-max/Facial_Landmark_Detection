import cv2
import mediapipe as mp

from mediapipe.tasks import python
from mediapipe.tasks.python import vision

from config import (
    MODEL_PATH,
    NUM_FACES,
    LEFT_EYE,
    RIGHT_EYE,
    NOSE,
    MOUTH
)


class FaceDetector:

    def __init__(self):

        # Load MediaPipe model

        base_options = python.BaseOptions(
            model_asset_path=MODEL_PATH
        )

        # Configure Face Landmarker

        options = vision.FaceLandmarkerOptions(
            base_options=base_options,
            running_mode=vision.RunningMode.VIDEO,
            num_faces=NUM_FACES
        )

        # Create detector

        self.detector = (
            vision.FaceLandmarker.create_from_options(
                options
            )
        )

        print("Face Detector Initialized!")


    def detect_face(self, frame, timestamp):

        # Convert BGR to RGB

        rgb_frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        # Convert image into MediaPipe format

        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_frame
        )

        # Detect facial landmarks

        results = self.detector.detect_for_video(
            mp_image,
            timestamp
        )

        return results


    def draw_landmarks(self, frame, results):

        height, width, _ = frame.shape

        if not results.face_landmarks:
            return frame

        # Process each detected face

        for face_landmarks in results.face_landmarks:

            # Draw all facial landmarks

            for landmark in face_landmarks:

                x = int(landmark.x * width)
                y = int(landmark.y * height)

                cv2.circle(
                    frame,
                    (x, y),
                    1,
                    (0, 255, 0),
                    -1
                )

            # Draw important facial features

            self.draw_feature(
                frame,
                face_landmarks,
                LEFT_EYE,
                width,
                height,
                (255, 0, 0)
            )

            self.draw_feature(
                frame,
                face_landmarks,
                RIGHT_EYE,
                width,
                height,
                (255, 0, 0)
            )

            self.draw_feature(
                frame,
                face_landmarks,
                NOSE,
                width,
                height,
                (0, 0, 255)
            )

            self.draw_feature(
                frame,
                face_landmarks,
                MOUTH,
                width,
                height,
                (0, 255, 255)
            )

        return frame


    def draw_feature(
        self,
        frame,
        landmarks,
        indexes,
        width,
        height,
        color
    ):

        for index in indexes:

            landmark = landmarks[index]

            x = int(landmark.x * width)
            y = int(landmark.y * height)

            cv2.circle(
                frame,
                (x, y),
                3,
                color,
                -1
            )


    def close(self):

        self.detector.close()