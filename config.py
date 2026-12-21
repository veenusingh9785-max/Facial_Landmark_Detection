# Model configuration

MODEL_PATH = "models/face_landmarker.task"

# Webcam configuration

CAMERA_INDEX = 0

WINDOW_NAME = "Facial Landmark Detection"

# Number of faces to detect

NUM_FACES = 1


# Eye landmark indexes

LEFT_EYE = [
    33, 133, 160, 159, 158, 157,
    173, 144, 145, 153, 154, 155
]

RIGHT_EYE = [
    362, 263, 387, 386, 385, 384,
    398, 373, 374, 380, 381, 382
]


# Nose landmark indexes

NOSE = [
    1, 2, 4, 5, 6, 19, 94, 168, 195
]


# Mouth landmark indexes

MOUTH = [
    61, 146, 91, 181, 84, 17,
    314, 405, 321, 375, 291, 308,
    78, 95, 88, 178, 87, 14,
    317, 402, 318, 324
]