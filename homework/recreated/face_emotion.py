import cv2
import streamlit as st


def main():
    st.set_page_config(page_title="Face and Emotion Demo", page_icon="🙂")
    st.title("Real-Time Face and Emotion Detection")
    st.write("The optional FER library supplies a pretrained facial-expression model. Predictions are uncertain and should not be treated as facts about a person.")
    if not st.button("Start camera"):
        st.info("Install the listed optional package, then start the camera. Press q in the camera window to stop.")
        return
    try:
        from fer import FER
    except ImportError:
        st.error("Install the optional `fer` package first.")
        return
    detector = FER(mtcnn=False)
    cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    camera = cv2.VideoCapture(0)
    while camera.isOpened():
        ok, frame = camera.read()
        if not ok:
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        for x, y, w, h in cascade.detectMultiScale(gray, 1.1, 5):
            roi = frame[y:y + h, x:x + w]
            predictions = detector.detect_emotions(roi)
            label = "expression uncertain"
            if predictions:
                emotion, score = max(predictions[0]["emotions"].items(), key=lambda item: item[1])
                label = f"{emotion}: {score:.2f}"
            cv2.rectangle(frame, (x, y), (x + w, y + h), (40, 220, 60), 2)
            cv2.putText(frame, label, (x, max(20, y - 8)), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (40, 220, 60), 2)
        cv2.imshow("Face and expression demo", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    camera.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
