import cv2
import mediapipe as mp
import pyautogui
import time

# Initialize camera
cap = cv2.VideoCapture(0)

# Initialize MediaPipe
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands()

# Finger tip IDs
tip_ids = [4, 8, 12, 16, 20]

# Delay control
last_action_time = 0

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)  # mirror image
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    result = hands.process(img_rgb)

    if result.multi_hand_landmarks:
        for handLms in result.multi_hand_landmarks:
            
            # Draw landmarks
            mp_draw.draw_landmarks(img, handLms, mp_hands.HAND_CONNECTIONS)

            # Finger detection
            fingers = []

            # Thumb
            if handLms.landmark[tip_ids[0]].x > handLms.landmark[tip_ids[0]-1].x:
                fingers.append(1)
            else:
                fingers.append(0)

            # Other fingers
            for i in range(1, 5):
                if handLms.landmark[tip_ids[i]].y < handLms.landmark[tip_ids[i]-2].y:
                    fingers.append(1)
                else:
                    fingers.append(0)

            # Show finger status
            cv2.putText(img, str(fingers), (10, 70),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

            # Gesture control with delay
            if time.time() - last_action_time > 2:

                # All fingers up → Play/Pause
                if fingers == [1, 1, 1, 1, 1]:
                    pyautogui.press('space')
                    cv2.putText(img, "PLAY/PAUSE", (10, 120),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
                    last_action_time = time.time()

                # Only thumb → Volume Up
                elif fingers == [1, 0, 0, 0, 0]:
                    pyautogui.press('volumeup')
                    cv2.putText(img, "VOLUME UP", (10, 120),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
                    last_action_time = time.time()

                # Fist → Volume Down
                elif fingers == [0, 0, 0, 0, 0]:
                    pyautogui.press('volumedown')
                    cv2.putText(img, "VOLUME DOWN", (10, 120),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
                    last_action_time = time.time()

    cv2.imshow("Gesture Media Controller", img)

    # Press ESC to exit
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()