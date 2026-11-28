import cv2
import streamlit as st
import streamlit.components.v1 as components


def main():
    st.set_page_config(page_title="Live Image Lab", page_icon="📷")
    st.title("Live Color Filters and Edge Detection")
    st.write("This optional local-camera demo uses OpenCV. Press **q** in the camera window to close it.")
    mode = st.selectbox("Mode", ["Color channel filter", "Grayscale", "Sepia", "Negative", "Blur", "Canny edges", "Sobel edges", "Laplacian edges", "Face boxes"])
    channel = st.selectbox("Color channel", ["Red", "Green", "Blue"])
    gain = st.slider("Channel intensity", 0.0, 2.0, 1.0, 0.05)
    if st.button("Open local camera"):
        components.html("<p>Camera window opens on this computer. Close it with q.</p>", height=35)
        camera = cv2.VideoCapture(0)
        cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
        channels = {"Blue": 0, "Green": 1, "Red": 2}
        while camera.isOpened():
            ok, frame = camera.read()
            if not ok:
                break
            if mode == "Color channel filter":
                frame[:, :, channels[channel]] = cv2.convertScaleAbs(frame[:, :, channels[channel]], alpha=gain)
            elif mode == "Grayscale":
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                frame = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
            elif mode == "Sepia":
                frame = cv2.transform(frame, [[0.272, 0.534, 0.131], [0.349, 0.686, 0.168], [0.393, 0.769, 0.189]])
            elif mode == "Negative":
                frame = 255 - frame
            elif mode == "Blur":
                frame = cv2.GaussianBlur(frame, (19, 19), 0)
            elif mode in ("Canny edges", "Sobel edges", "Laplacian edges"):
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                if mode == "Canny edges":
                    edges = cv2.Canny(gray, 60, 150)
                elif mode == "Sobel edges":
                    x = cv2.Sobel(gray, cv2.CV_64F, 1, 0)
                    y = cv2.Sobel(gray, cv2.CV_64F, 0, 1)
                    edges = cv2.convertScaleAbs(cv2.magnitude(x, y))
                else:
                    edges = cv2.convertScaleAbs(cv2.Laplacian(gray, cv2.CV_64F))
                frame = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
            elif mode == "Face boxes":
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                for x, y, w, h in cascade.detectMultiScale(gray, 1.1, 5):
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (40, 220, 40), 2)
            cv2.imshow("Live Image Lab", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
