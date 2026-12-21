import cv2
import time
import os
import tkinter as tk

from detector import FaceDetector

from config import (
    CAMERA_INDEX,
    WINDOW_NAME
)


def main():

    # Initialize webcam

    cap = cv2.VideoCapture(CAMERA_INDEX)

    if not cap.isOpened():

        print("Error: Cannot open webcam!")

        return

    # Create detector object

    face_detector = FaceDetector()

    # Create output folder

    os.makedirs("output", exist_ok=True)

    print("--------------------------------")

    print("FACIAL LANDMARK DETECTION")

    print("--------------------------------")

    print("Press Q to quit")

    print("Press S to save image")


    start_time = time.perf_counter()

    last_timestamp = -1

    # Get screen dimensions
    root = tk.Tk()

    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    root.destroy()

    # Create a resizable OpenCV window
    cv2.namedWindow(WINDOW_NAME, cv2.WINDOW_NORMAL)

    # Resize window
    cv2.resizeWindow(
        WINDOW_NAME,
        screen_width,
        screen_height - 80
    )

    while True:

        # Read webcam frame

        success, frame = cap.read()

        if not success:

            print("Failed to capture frame")

            break


        # Calculate timestamp

        timestamp = int(
            (time.perf_counter() - start_time) * 1000
        )

        # Ensure timestamp increases

        timestamp = max(
            timestamp,
            last_timestamp + 1
        )

        last_timestamp = timestamp


        # Detect facial landmarks

        results = face_detector.detect_face(
            frame,
            timestamp
        )


        # Draw landmarks

        output_frame = face_detector.draw_landmarks(
            frame,
            results
        )


        # Display information

        cv2.putText(
            output_frame,
            "Facial Landmark Detection",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )


        # Display webcam output

        cv2.imshow(
            WINDOW_NAME,
            output_frame
        )


        # Keyboard controls

        key = cv2.waitKey(1) & 0xFF


        # Quit application

        if key == ord('q'):

            break


        # Save output image

        elif key == ord('s'):

            filename = (
                f"output/face_{int(time.time())}.jpg"
            )

            cv2.imwrite(
                filename,
                output_frame
            )

            print("Image saved:", filename)


    # Release resources

    cap.release()

    face_detector.close()

    cv2.destroyAllWindows()

    print("Application Closed!")


if __name__ == "__main__":

    main()