from pathlib import Path
import pickle
import cv2
from database import get_users, mark_attendance

CASCADE = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")


def recognize_and_mark(conf_threshold: float = 70):
    model_file = Path("data/models/lbph_model.yml")
    label_file = Path("data/models/label_map.pkl")
    if not model_file.exists() or not label_file.exists():
        raise RuntimeError("Model files missing. Run train_model.py first.")

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.read(str(model_file))
    label_map = pickle.loads(label_file.read_bytes())
    user_map = {code: name for code, name in get_users()}

    cap = cv2.VideoCapture(0)
    seen = set()

    while True:
        ok, frame = cap.read()
        if not ok:
            continue
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = CASCADE.detectMultiScale(gray, 1.2, 5)

        for (x, y, w, h) in faces:
            face = cv2.resize(gray[y : y + h, x : x + w], (200, 200))
            label, conf = recognizer.predict(face)
            user_code = label_map.get(label, "Unknown")
            name = user_map.get(user_code, user_code)
            recognized = conf < conf_threshold

            text = f"{name} ({conf:.1f})" if recognized else "Unknown"
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0) if recognized else (0, 0, 255), 2)
            cv2.putText(frame, text, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

            if recognized and user_code not in seen:
                mark_attendance(user_code, name)
                seen.add(user_code)

        cv2.imshow("Face Recognition Attendance - Press Q to Quit", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    recognize_and_mark()
