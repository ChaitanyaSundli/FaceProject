from pathlib import Path
from datetime import datetime
import cv2
import mediapipe as mp
import numpy as np
from database import add_alert


LEFT_EYE = 33
RIGHT_EYE = 263
NOSE_TIP = 1


def run_anti_cheat(max_yaw_diff: float = 0.12):
    mp_mesh = mp.solutions.face_mesh.FaceMesh(max_num_faces=1, refine_landmarks=True)
    cap = cv2.VideoCapture(0)
    evidence_dir = Path("data/evidence")
    evidence_dir.mkdir(parents=True, exist_ok=True)

    while True:
        ok, frame = cap.read()
        if not ok:
            continue

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = mp_mesh.process(rgb)
        status = "Normal"

        if result.multi_face_landmarks:
            lm = result.multi_face_landmarks[0].landmark
            left = np.array([lm[LEFT_EYE].x, lm[LEFT_EYE].y])
            right = np.array([lm[RIGHT_EYE].x, lm[RIGHT_EYE].y])
            nose = np.array([lm[NOSE_TIP].x, lm[NOSE_TIP].y])
            eye_center = (left + right) / 2
            yaw = nose[0] - eye_center[0]

            if abs(yaw) > max_yaw_diff:
                status = "ALERT: Head turned"
                ts = datetime.now().strftime("%Y%m%d_%H%M%S")
                img_path = evidence_dir / f"alert_{ts}.jpg"
                cv2.imwrite(str(img_path), frame)
                add_alert(None, f"Suspicious head turn detected (yaw={yaw:.3f})", str(img_path))

        cv2.putText(frame, status, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255) if "ALERT" in status else (0, 255, 0), 2)
        cv2.imshow("Anti-Cheat Monitor - Press Q to Quit", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run_anti_cheat()
