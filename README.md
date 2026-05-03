# Facial Recognition Attendance System (Anti-Cheating)

## Quick Start (for submission demo)

1. Create virtual environment and install dependencies:
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

2. Launch dashboard:
```bash
streamlit run main.py
```

3. Add users from sidebar (user code + name).

4. Capture face dataset per user:
```bash
python face_capture.py
```

5. Train recognizer:
```bash
python train_model.py
```

6. Run live attendance recognition:
```bash
python recognition.py
```

7. Run anti-cheat monitor:
```bash
python anti_cheat.py
```

8. Export attendance and alert reports:
```bash
python reports.py
```

## Project Structure
- `main.py` - Streamlit dashboard.
- `database.py` - SQLite data layer.
- `face_capture.py` - Face image collection.
- `train_model.py` - LBPH model training.
- `recognition.py` - Live face recognition + attendance marking.
- `anti_cheat.py` - Head-turn detection and alert evidence capture.
- `reports.py` - CSV/XLSX export.

## Notes for Evaluation
- Uses local SQLite DB for easy one-day setup with no server dependency.
- Requires webcam access.
- `opencv-contrib-python` is mandatory (for `cv2.face.LBPHFaceRecognizer_create`).
