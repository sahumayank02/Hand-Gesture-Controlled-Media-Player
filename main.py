import cv2
import mediapipe as mp
import pyautogui
import time
import os

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
RunningMode = mp.tasks.vision.RunningMode

MODEL_PATH = "hand_landmarker.task"

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        "hand_landmarker.task not found in project folder!"
    )

options = HandLandmarkerOptions(
    base_options=BaseOptions(
        model_asset_path=MODEL_PATH
    ),
    running_mode=RunningMode.VIDEO,
    num_hands=1,
    min_hand_detection_confidence=0.7,
    min_hand_presence_confidence=0.7,
    min_tracking_confidence=0.7
)

connections = [
    (0, 1), (1, 2), (2, 3), (3, 4),
    (0, 5), (5, 6), (6, 7), (7, 8),
    (5, 9), (9, 10), (10, 11), (11, 12),
    (9, 13), (13, 14), (14, 15), (15, 16),
    (13, 17), (17, 18), (18, 19), (19, 20),
    (0, 17)
]


def count_fingers(landmarks):

    fingers = []

    # Thumb
    if landmarks[4].x < landmarks[3].x:
        fingers.append(1)
    else:
        fingers.append(0)

    # Index finger
    if landmarks[8].y < landmarks[6].y:
        fingers.append(1)
    else:
        fingers.append(0)

    # Middle finger
    if landmarks[12].y < landmarks[10].y:
        fingers.append(1)
    else:
        fingers.append(0)

    # Ring finger
    if landmarks[16].y < landmarks[14].y:
        fingers.append(1)
    else:
        fingers.append(0)

    # Little finger
    if landmarks[20].y < landmarks[18].y:
        fingers.append(1)
    else:
        fingers.append(0)

    return sum(fingers)


last_action_time = 0
cooldown = 1.0

def control_media(finger_count):

    global last_action_time

    current_time = time.time()

    if current_time - last_action_time < cooldown:
        return "Waiting..."

    if finger_count == 0:

        pyautogui.press("space")
        action = "PAUSE / PLAY"

    elif finger_count == 5:

        pyautogui.press("space")
        action = "PLAY / PAUSE"

    elif finger_count == 1:

        pyautogui.press("volumeup")
        action = "VOLUME UP"

    elif finger_count == 2:

        pyautogui.press("volumedown")
        action = "VOLUME DOWN"

    elif finger_count == 3:

        pyautogui.press("nexttrack")
        action = "NEXT TRACK"

    elif finger_count == 4:

        pyautogui.press("prevtrack")
        action = "PREVIOUS TRACK"

    else:
        return "NO ACTION"

    last_action_time = current_time

    return action

def draw_hand(frame, landmarks):

    height, width, _ = frame.shape

    points = []

    for landmark in landmarks:

        x = int(landmark.x * width)
        y = int(landmark.y * height)

        points.append((x, y))

        cv2.circle(
            frame,
            (x, y),
            5,
            (0, 255, 0),
            -1
        )

    for start, end in connections:

        cv2.line(
            frame,
            points[start],
            points[end],
            (255, 0, 255),
            2
        )

def main():

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Webcam not detected!")
        return

    print("Hand Gesture Media Player Started")
    print("Press Q to exit")

    last_timestamp = 0

    with HandLandmarker.create_from_options(options) as landmarker:

        while True:

            success, frame = cap.read()

            if not success:
                print("Camera frame not received")
                break

            # Mirror webcam
            frame = cv2.flip(frame, 1)

            # Convert BGR to RGB
            rgb_frame = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2RGB
            )

            # Create MediaPipe image
            mp_image = mp.Image(
                image_format=mp.ImageFormat.SRGB,
                data=rgb_frame
            )

            # Video timestamp in milliseconds
            timestamp = int(time.monotonic() * 1000)

            if timestamp <= last_timestamp:
                timestamp = last_timestamp + 1

            last_timestamp = timestamp

            # Detect hands
            results = landmarker.detect_for_video(
                mp_image,
                timestamp
            )

            finger_count = 0
            action = "NO HAND DETECTED"

            if results.hand_landmarks:

                for hand_landmarks in results.hand_landmarks:

                    # Draw landmarks
                    draw_hand(frame, hand_landmarks)

                    # Count fingers
                    finger_count = count_fingers(
                        hand_landmarks
                    )

                    # Gesture control
                    action = control_media(
                        finger_count
                    )

            cv2.rectangle(
                frame,
                (0, 0),
                (frame.shape[1], 110),
                (30, 30, 30),
                -1
            )

            cv2.putText(
                frame,
                f"Fingers: {finger_count}",
                (20, 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                f"Action: {action}",
                (20, 75),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2
            )

            cv2.imshow(
                "Hand Gesture Media Player",
                frame
            )

            # Exit using Q
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    cap.release()
    cv2.destroyAllWindows()

    print("Media Player Closed")


if __name__ == "__main__":
    main()