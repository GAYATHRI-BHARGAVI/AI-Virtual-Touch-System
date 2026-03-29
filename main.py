import cv2
import pyautogui
import numpy as np
from hand_tracking import HandTracker

cap = cv2.VideoCapture(0)
tracker = HandTracker()

screen_w, screen_h = pyautogui.size()

# Smoothing variables
prev_x, prev_y = 0, 0
smoothening = 5

# Frame margin (control area)
frame_margin = 100

# Click state
clicking = False

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)

    h, w, _ = img.shape

    # Draw control rectangle
    cv2.rectangle(img, (frame_margin, frame_margin),
                  (w - frame_margin, h - frame_margin),
                  (255, 0, 255), 2)

    img = tracker.find_hands(img)
    lm_list = tracker.get_position(img)

    if lm_list:
        # Index finger tip
        x, y = lm_list[8][1], lm_list[8][2]

        # Convert coordinates
        x1 = np.interp(x, (frame_margin, w - frame_margin), (0, screen_w))
        y1 = np.interp(y, (frame_margin, h - frame_margin), (0, screen_h))

        # Smooth movement
        curr_x = prev_x + (x1 - prev_x) / smoothening
        curr_y = prev_y + (y1 - prev_y) / smoothening

        pyautogui.moveTo(curr_x, curr_y)

        prev_x, prev_y = curr_x, curr_y

        # Thumb tip
        thumb_x, thumb_y = lm_list[4][1], lm_list[4][2]

        # Distance
        distance = ((x - thumb_x)**2 + (y - thumb_y)**2)**0.5

        # Click only inside control area
        if frame_margin < x < w - frame_margin and frame_margin < y < h - frame_margin:

            if distance < 40:
                clicking = True

            if distance > 60 and clicking:
                pyautogui.click()
                clicking = False

    cv2.imshow("Virtual Touch", img)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()