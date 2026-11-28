import argparse
import math
import time
import cv2
import numpy as np
import mediapipe as mp


def distance(a, b):
    return math.hypot(a.x - b.x, a.y - b.y)


def hand_landmarks(frame, detector):
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = detector.process(rgb)
    return result.multi_hand_landmarks[0].landmark if result.multi_hand_landmarks else None


def draw_mode():
    camera = cv2.VideoCapture(0)
    canvas = None
    lower = np.array([35, 70, 70])
    upper = np.array([90, 255, 255])
    while camera.isOpened():
        ok, frame = camera.read()
        if not ok:
            break
        frame = cv2.flip(frame, 1)
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, lower, upper)
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if canvas is None:
            canvas = np.zeros_like(frame)
        if contours:
            contour = max(contours, key=cv2.contourArea)
            if cv2.contourArea(contour) > 500:
                x, y, w, h = cv2.boundingRect(contour)
                center = (x + w // 2, y + h // 2)
                cv2.circle(canvas, center, 7, (0, 255, 0), -1)
        combined = cv2.addWeighted(frame, 0.75, canvas, 0.8, 0)
        cv2.putText(combined, "Track the selected color | c clear | q quit", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        cv2.imshow("Gesture drawing", combined)
        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break
        if key == ord("c"):
            canvas[:] = 0
    camera.release()
    cv2.destroyAllWindows()


def scroll_mode():
    import pyautogui
    hands = mp.solutions.hands.Hands(max_num_hands=1, min_detection_confidence=0.6, min_tracking_confidence=0.6)
    camera = cv2.VideoCapture(0)
    previous_y = None
    last_scroll = 0.0
    while camera.isOpened():
        ok, frame = camera.read()
        if not ok:
            break
        frame = cv2.flip(frame, 1)
        points = hand_landmarks(frame, hands)
        label = "Show open palm and move hand up/down"
        if points:
            tips = (8, 12, 16, 20)
            joints = (6, 10, 14, 18)
            open_palm = all(points[tip].y < points[joint].y for tip, joint in zip(tips, joints))
            closed_fist = all(points[tip].y > points[joint].y for tip, joint in zip(tips, joints))
            if time.time() - last_scroll > 0.2 and open_palm:
                pyautogui.scroll(3)
                last_scroll = time.time()
                label = "Open palm: scrolling up"
            elif time.time() - last_scroll > 0.2 and closed_fist:
                pyautogui.scroll(-3)
                last_scroll = time.time()
                label = "Closed fist: scrolling down"
        cv2.putText(frame, label, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 240, 0), 2)
        cv2.imshow("Gesture scrolling", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    camera.release()
    hands.close()
    cv2.destroyAllWindows()


def control_mode():
    import screen_brightness_control as brightness_control
    from ctypes import POINTER, cast
    from comtypes import CLSCTX_ALL
    from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
    hands = mp.solutions.hands.Hands(max_num_hands=1, min_detection_confidence=0.6)
    camera = cv2.VideoCapture(0)
    endpoint = AudioUtilities.GetSpeakers().Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    volume_control = cast(endpoint, POINTER(IAudioEndpointVolume))
    last_percent = None
    while camera.isOpened():
        ok, frame = camera.read()
        if not ok:
            break
        frame = cv2.flip(frame, 1)
        points = hand_landmarks(frame, hands)
        if points:
            gap = distance(points[4], points[8])
            percent = int(np.interp(gap, [0.025, 0.25], [0, 100]))
            level = "Low" if percent < 35 else "Medium" if percent < 70 else "High"
            if last_percent is None or abs(percent - last_percent) >= 3:
                volume_control.SetMasterVolumeLevelScalar(percent / 100, None)
                try:
                    brightness_control.set_brightness(percent)
                except Exception:
                    pass
                last_percent = percent
            cv2.line(frame, (int(points[4].x * frame.shape[1]), int(points[4].y * frame.shape[0])),
                     (int(points[8].x * frame.shape[1]), int(points[8].y * frame.shape[0])), (255, 0, 255), 3)
            cv2.putText(frame, f"Distance: {gap:.3f} | {percent}% | {level}", (10, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 255, 0), 2)
            cv2.putText(frame, "Pinch thumb and index to change system volume and brightness", (10, 65), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        cv2.imshow("Gesture volume and brightness meter", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    camera.release()
    hands.close()
    cv2.destroyAllWindows()


def photo_mode():
    hands = mp.solutions.hands.Hands(max_num_hands=1, min_detection_confidence=0.6)
    camera = cv2.VideoCapture(0)
    filters = ["Original", "Grayscale", "Sepia", "Negative", "Blur"]
    selected = 0
    last_action = 0.0
    while camera.isOpened():
        ok, frame = camera.read()
        if not ok:
            break
        frame = cv2.flip(frame, 1)
        points = hand_landmarks(frame, hands)
        if points and time.time() - last_action > 1.0:
            thumb = points[4]
            touching_index = distance(thumb, points[8]) < 0.045
            touching_middle = distance(thumb, points[12]) < 0.045
            if touching_index:
                cv2.imwrite("gesture_capture.png", frame)
                last_action = time.time()
            elif touching_middle:
                selected = (selected + 1) % len(filters)
                last_action = time.time()
        mode = filters[selected]
        if mode == "Grayscale":
            out = cv2.cvtColor(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
        elif mode == "Sepia":
            out = cv2.transform(frame, np.array([[0.272, 0.534, 0.131], [0.349, 0.686, 0.168], [0.393, 0.769, 0.189]]))
        elif mode == "Negative":
            out = 255 - frame
        elif mode == "Blur":
            out = cv2.GaussianBlur(frame, (21, 21), 0)
        else:
            out = frame
        cv2.putText(out, f"Filter: {mode} | thumb-index capture | thumb-middle next | q quit", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.53, (20, 250, 20), 2)
        cv2.imshow("Gesture photo studio", out)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    camera.release()
    hands.close()
    cv2.destroyAllWindows()


def main():
    parser = argparse.ArgumentParser(description="Camera gesture project demonstrations")
    parser.add_argument("project", choices=["draw", "scroll", "controls", "photo"])
    mode = parser.parse_args().project
    {"draw": draw_mode, "scroll": scroll_mode, "controls": control_mode, "photo": photo_mode}[mode]()


if __name__ == "__main__":
    main()
