from pathlib import Path
import cv2

CASCADE = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")


def capture_faces(user_code: str, samples: int = 40):
    out_dir = Path("data/dataset") / user_code
    out_dir.mkdir(parents=True, exist_ok=True)

    cam = cv2.VideoCapture(0)
    count = 0
    while count < samples:
        ok, frame = cam.read()
        if not ok:
            continue
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = CASCADE.detectMultiScale(gray, 1.2, 5)
        for (x, y, w, h) in faces:
            crop = gray[y : y + h, x : x + w]
            crop = cv2.resize(crop, (200, 200))
            cv2.imwrite(str(out_dir / f"{count:03d}.jpg"), crop)
            count += 1
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            break
        cv2.putText(frame, f"Captured: {count}/{samples}", (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        cv2.imshow("Capture Faces - Press Q to Quit", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cam.release()
    cv2.destroyAllWindows()
    return count


if __name__ == "__main__":
    user = input("Enter user code: ").strip()
    print(f"Captured {capture_faces(user)} images")
