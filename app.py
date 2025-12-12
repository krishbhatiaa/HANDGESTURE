import cv2
import mediapipe as mp

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
mp_draw = mp.solutions.drawing_utils

# Open webcam
cap = cv2.VideoCapture(0)

def classify_gesture(lm):
    """
    lm: list of 21 hand landmarks
    Returns: 'Rock', 'Paper', 'Scissors', or 'Unknown'
    """
    # Finger states: True if finger is up
    finger_up = lambda tip, pip: lm[tip].y < lm[pip].y

    index = finger_up(8,6)
    middle = finger_up(12,10)
    ring = finger_up(16,14)
    pinky = finger_up(20,18)
    thumb = lm[4].x < lm[3].x  # simplified thumb check

    # Gesture rules
    if not index and not middle and not ring and not pinky:
        return "Rock"
    if index and middle and ring and pinky and thumb:
        return "Paper"
    if index and middle and not ring and not pinky:
        return "Scissors"
    return "Unknown"

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)  # mirror image
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            # Gesture classification
            gesture = classify_gesture(hand_landmarks.landmark)
            cv2.putText(frame, f'Gesture: {gesture}', (10, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0,255,0), 3)
    else:
        cv2.putText(frame, "No hand detected", (10,50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0,0,255), 3)

    cv2.imshow("Rock Paper Scissors", frame)

    if cv2.waitKey(1) & 0xFF == 27:  # ESC to exit
        break

cap.release()
cv2.destroyAllWindows()
