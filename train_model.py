from pathlib import Path
import cv2
import numpy as np
import pickle


def train_model():
    dataset = Path("data/dataset")
    model_dir = Path("data/models")
    model_dir.mkdir(parents=True, exist_ok=True)

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    faces, labels = [], []
    label_map = {}
    idx = 0

    for user_dir in sorted(dataset.glob("*")):
        if not user_dir.is_dir():
            continue
        label_map[idx] = user_dir.name
        for img in user_dir.glob("*.jpg"):
            arr = cv2.imread(str(img), cv2.IMREAD_GRAYSCALE)
            if arr is None:
                continue
            faces.append(arr)
            labels.append(idx)
        idx += 1

    if not faces:
        raise RuntimeError("No training images found. Capture faces first.")

    recognizer.train(faces, np.array(labels))
    recognizer.save(str(model_dir / "lbph_model.yml"))
    with open(model_dir / "label_map.pkl", "wb") as f:
        pickle.dump(label_map, f)


if __name__ == "__main__":
    train_model()
    print("Model trained successfully")
