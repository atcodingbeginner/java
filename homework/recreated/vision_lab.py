import cv2
import numpy as np
import streamlit as st
from PIL import Image


def to_rgb(image):
    return np.array(image.convert("RGB"))


def apply_filter(rgb, name, strength=1.0):
    bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
    if name == "Grayscale":
        out = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
        return cv2.cvtColor(out, cv2.COLOR_GRAY2RGB)
    if name == "Sepia":
        matrix = np.array([[0.272, 0.534, 0.131], [0.349, 0.686, 0.168], [0.393, 0.769, 0.189]])
        out = cv2.transform(bgr, matrix)
        return cv2.cvtColor(np.clip(out, 0, 255).astype(np.uint8), cv2.COLOR_BGR2RGB)
    if name == "Negative":
        return 255 - rgb
    if name == "Blur":
        size = max(3, int(3 + strength * 16) | 1)
        return cv2.cvtColor(cv2.GaussianBlur(bgr, (size, size), 0), cv2.COLOR_BGR2RGB)
    return rgb


def edge_image(rgb, method, low, high):
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    if method == "Canny":
        result = cv2.Canny(gray, low, high)
    elif method == "Sobel":
        x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
        y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
        result = cv2.convertScaleAbs(cv2.magnitude(x, y))
    else:
        result = cv2.convertScaleAbs(cv2.Laplacian(gray, cv2.CV_64F))
    return cv2.cvtColor(result, cv2.COLOR_GRAY2RGB)


def normalized_depth(depth):
    depth = np.asarray(depth, dtype=np.float32)
    lo, hi = float(np.min(depth)), float(np.max(depth))
    if hi == lo:
        return np.zeros_like(depth)
    return (depth - lo) / (hi - lo)


def pose_score(points):
    shoulder_l, elbow_l, wrist_l, shoulder_r, elbow_r, wrist_r = points
    def angle(a, b, c):
        first = np.array(a, dtype=float) - np.array(b, dtype=float)
        second = np.array(c, dtype=float) - np.array(b, dtype=float)
        return float(np.degrees(np.arctan2(first[1], first[0]) - np.arctan2(second[1], second[0])) % 360)
    left = angle(shoulder_l, elbow_l, wrist_l)
    right = angle(shoulder_r, elbow_r, wrist_r)
    left_error = abs((left - 180 + 180) % 360 - 180)
    right_error = abs((right - 180 + 180) % 360 - 180)
    score = max(0.0, 100.0 - left_error * 0.3 - right_error * 0.3)
    return left, right, score


def grabcut_rgba(rgb, x, y, width, height):
    bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
    mask = np.zeros(bgr.shape[:2], np.uint8)
    bg_model = np.zeros((1, 65), np.float64)
    fg_model = np.zeros((1, 65), np.float64)
    rect = (int(x), int(y), int(width), int(height))
    cv2.grabCut(bgr, mask, rect, bg_model, fg_model, 5, cv2.GC_INIT_WITH_RECT)
    alpha = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
    rgba = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGBA)
    rgba[:, :, 3] = alpha
    return rgba


def main():
    st.set_page_config(page_title="Computer Vision Project Studio", layout="wide")
    st.title("Computer Vision Project Studio")
    project = st.sidebar.selectbox("Project", [
        "Image filters and edge detection", "Color filter with adjustable channels",
        "Image manipulation and width annotation", "Poster style studio", "Sticker cut-out",
        "ID card cut-out", "Depth map check", "Dance pose judge", "Library camera guesses",
        "Face detection preview", "Gesture color tracker",
    ])
    upload = st.file_uploader("Choose an image", type=["png", "jpg", "jpeg"])
    if project == "Dance pose judge":
        st.write("Enter arm landmark coordinates and confidence values for each of the three pose moments.")
        labels = ["Left shoulder", "Left elbow", "Left wrist", "Right shoulder", "Right elbow", "Right wrist"]
        defaults = [(100, 100), (150, 100), (200, 100), (300, 100), (250, 100), (200, 100)]
        frames = []
        for moment, col in enumerate(st.columns(3)):
            with col:
                st.subheader(f"Moment {moment + 1}")
                points = []
                for label, default in zip(labels, defaults):
                    pair = st.text_input(f"{label} x,y", f"{default[0]},{default[1]}", key=f"{moment}-{label}")
                    try:
                        points.append(tuple(float(value.strip()) for value in pair.split(",", 1)))
                    except ValueError:
                        points.append((0.0, 0.0))
                confidence = [st.slider(label + " confidence", 0.0, 1.0, 0.9, 0.05, key=f"{moment}-{label}-confidence")
                              for label in ("Left elbow", "Left wrist", "Right elbow", "Right wrist")]
                frames.append((points, confidence))
        minimum_confidence = st.slider("Minimum confidence", 0.0, 1.0, 0.5, 0.05)
        if st.button("Score pose"):
            results = []
            for moment, (points, confidence) in enumerate(frames, 1):
                left, right, score = pose_score(points)
                unsure = [name.lower() for name, value in zip(("Left elbow", "Left wrist", "Right elbow", "Right wrist"), confidence) if value < minimum_confidence]
                if unsure:
                    score = 0.0
                results.append((score, moment, left, right, unsure))
            best = max(results, key=lambda result: result[0])
            st.metric("Best T-pose match", f"Moment {best[1]} · {best[0]:.1f}/100")
            for score, moment, left, right, unsure in results:
                warning = f"; unsure: {', '.join(unsure)}" if unsure else ""
                st.write(f"Moment {moment}: left arm {left:.1f}°, right arm {right:.1f}°, score {score:.1f}{warning}")
        return
    if project == "Depth map check":
        data = st.text_area("Depth map rows (comma separated)", "0.2,0.4,0.8\n0.1,0.5,0.9\n0.1,0.3,0.6")
        try:
            depth = np.array([[float(v) for v in row.split(",")] for row in data.splitlines() if row.strip()])
            norm = normalized_depth(depth)
            st.write("Normalised depth (relative values, no physical unit):")
            st.dataframe(np.round(norm, 3))
            cx = int(st.slider("Toy box column", 0, max(0, depth.shape[1] - 1), min(1, depth.shape[1] - 1)))
            st.write("The toy box is on the left." if cx < depth.shape[1] / 2 else "The toy box is on the right.")
            st.line_chart(norm[:, cx])
        except Exception as exc:
            st.error(f"Check the numeric grid: {exc}")
        return
    if project == "Library camera guesses":
        labels = ["book", "person", "chair", "cat", "shelf", "window"]
        scores = st.multiselect("Candidate labels", labels, default=labels)
        values = [st.slider(label + " confidence", 0.0, 1.0, float(v), 0.05) for label, v in zip(scores, np.linspace(0.92, 0.27, max(1, len(scores))))]
        threshold = st.slider("Confidence threshold", 0.0, 1.0, 0.5)
        if values:
            best = int(np.argmax(values))
            st.write(f"Best guess: **{scores[best]}** ({values[best]:.2f})")
            st.write("Kept guesses:", [f"{name} ({value:.2f})" for name, value in zip(scores, values) if value >= threshold])
        return
    if project == "Gesture color tracker":
        st.info("The live camera gesture version uses OpenCV and MediaPipe. This page provides the image-processing projects; see the standalone gesture scripts for camera controls.")
        return
    if upload is None:
        st.info("Upload an image to continue. For the cut-out projects, choose a photo with a clear subject.")
        return
    rgb = to_rgb(Image.open(upload))
    if project == "Sticker cut-out" or project == "ID card cut-out":
        height, width = rgb.shape[:2]
        st.caption("Select an approximate rectangle around the subject. GrabCut estimates a foreground mask; inspect the result before using it.")
        x = st.slider("Left", 0, max(0, width - 1), width // 4)
        y = st.slider("Top", 0, max(0, height - 1), height // 4)
        w = st.slider("Rectangle width", 1, width - x, max(1, width // 2))
        h = st.slider("Rectangle height", 1, height - y, max(1, height // 2))
        if st.button("Cut out subject"):
            result = grabcut_rgba(rgb, x, y, w, h)
            if project == "ID card cut-out":
                card = np.zeros((600, 400, 3), dtype=np.uint8)
                card[:] = (38, 91, 170)
                cut = Image.fromarray(result).convert("RGBA")
                cut.thumbnail((280, 420))
                card_img = Image.fromarray(card).convert("RGBA")
                card_img.alpha_composite(cut, ((400 - cut.width) // 2, 30))
                st.image(card_img, caption="Blue ID card composite")
                import io
                buffer = io.BytesIO()
                card_img.save(buffer, format="PNG")
                st.download_button("Download ID card", buffer.getvalue(), "id_card.png", "image/png")
            else:
                st.image(result, caption="Transparent sticker cut-out")
                out = Image.fromarray(result)
                import io
                buffer = io.BytesIO()
                out.save(buffer, format="PNG")
                st.download_button("Download transparent PNG", buffer.getvalue(), "sticker.png", "image/png")
        return
    if project in ("Image filters and edge detection", "Color filter with adjustable channels"):
        if project == "Color filter with adjustable channels":
            gains = [st.slider(label + " channel", 0.0, 2.0, 1.0, 0.05) for label in ("Red", "Green", "Blue")]
            out = np.clip(rgb.astype(np.float32) * np.array(gains).reshape(1, 1, 3), 0, 255).astype(np.uint8)
            name = st.selectbox("Extra filter", ["None", "Grayscale", "Sepia", "Negative", "Blur"])
            if name != "None":
                out = apply_filter(out, name)
        else:
            method = st.selectbox("Operation", ["Grayscale", "Sepia", "Negative", "Blur", "Edge detection"])
            if method == "Edge detection":
                edge_method = st.selectbox("Edge method", ["Sobel", "Canny", "Laplacian"])
                low, high = st.slider("Canny thresholds", 0, 255, (60, 150))
                out = edge_image(rgb, edge_method, low, high)
            else:
                out = apply_filter(rgb, method, st.slider("Blur strength", 0.0, 1.0, 0.4))
        a, b = st.columns(2)
        a.image(rgb, caption="Original")
        b.image(out, caption="Result")
        if st.button("Save result"):
            import io
            buffer = io.BytesIO()
            Image.fromarray(out).save(buffer, format="PNG")
            st.download_button("Download PNG", buffer.getvalue(), "vision_result.png", "image/png")
        return
    if project == "Image manipulation and width annotation":
        rotation = st.slider("Rotation", -180, 180, 0)
        brightness = st.slider("Brightness", -100, 100, 0)
        scale = st.slider("Crop scale", 0.2, 1.0, 1.0, 0.05)
        h, w = rgb.shape[:2]
        crop = rgb[:max(1, int(h * scale)), :max(1, int(w * scale))]
        matrix = cv2.getRotationMatrix2D((crop.shape[1] / 2, crop.shape[0] / 2), rotation, 1)
        out = cv2.warpAffine(crop, matrix, (crop.shape[1], crop.shape[0]))
        out = np.clip(out.astype(np.int16) + brightness, 0, 255).astype(np.uint8)
        marked = out.copy()
        yy = min(40, marked.shape[0] - 1)
        cv2.arrowedLine(marked, (3, yy), (marked.shape[1] - 3, yy), (255, 40, 30), 2, tipLength=0.03)
        cv2.arrowedLine(marked, (marked.shape[1] - 3, yy + 10), (3, yy + 10), (255, 40, 30), 2, tipLength=0.03)
        st.write(f"Image width: {out.shape[1]} pixels")
        st.image(marked, caption="Rotated, cropped, brightness-adjusted, and width-annotated image")
        return
    if project == "Poster style studio":
        styles = st.multiselect("Poster styles", ["Warm film", "Cool neon", "Monochrome"], default=["Warm film", "Cool neon", "Monochrome"])
        for style in styles:
            if style == "Warm film":
                out = apply_filter(rgb, "Sepia")
            elif style == "Cool neon":
                hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
                hsv[:, :, 0] = (hsv[:, :, 0] + 85) % 180
                out = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)
            else:
                out = apply_filter(rgb, "Grayscale")
            st.image(out, caption=style)
        st.caption("These are local poster-style effects; generative image models and video mattes require separate model weights.")
        return
    if project == "Face detection preview":
        gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
        cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
        faces = cascade.detectMultiScale(gray, 1.1, 5)
        marked = rgb.copy()
        for x, y, w, h in faces:
            cv2.rectangle(marked, (x, y), (x + w, y + h), (50, 220, 80), 2)
        st.image(marked, caption=f"Detected {len(faces)} face(s)")
        st.caption("Face boxes do not identify a person's emotions. A separate validated emotion model is needed for that assignment.")


if __name__ == "__main__":
    main()
