# Facial Recognition Attendance System (Anti-Cheating Technology)

## Project Report Submitted in Partial Fulfilment of the Requirements for the Degree of
**BACHELOR OF TECHNOLOGY IN COMPUTER SCIENCE AND ENGINEERING**

### Submitted by
- Tribhuvan Singh: 1000019247  
- Ayush Kumar Singh: 1000017747  
- Raghav Kashyap: 1000019280  

### Under the Supervision of
**Mrs. Shalini Kuchhal (Assistant Professor SOC)**

**DIT UNIVERSITY, DEHRADUN**  
(State Private University through State Legislature Act No. 10 of 2013 of Uttarakhand and approved by UGC)  
Mussoorie Diversion Road, Dehradun, Uttarakhand – 248009, India.  
**May, 2026**

---

## DECLARATION

We declare that this written submission represents our ideas in our own words and where others' ideas or words have been included, we have adequately cited and referenced the original sources. We also declare that we have adhered to all principles of academic honesty and integrity and have not misrepresented or fabricated or falsified any idea/data/fact/source in our submission. We understand that any violation of the above will be cause for disciplinary action by the University and can also evoke penal action from the sources which have thus not been properly cited or from whom proper permission has not been taken when needed.

The plagiarism check report is attached at the end of this document.

- Name of the Student: Tribhuvan Singh — Signature and Date: __________
- Name of the Student: Ayush Kumar Singh — Signature and Date: __________
- Name of the Student: Raghav Kashyap — Signature and Date: __________

---

## ACKNOWLEDGEMENT

This project has required a lot of effort and dedication from our team. It would not have been feasible without the generous support and assistance of many people. We would like to express our heartfelt gratitude to every one of them.

First and foremost, we are grateful to our project advisor, Mrs. Shalini Kuchhal, for invaluable guidance in advancing our study. We are thankful for the time and attention devoted to us, as well as for providing a methodical approach to completing our work on time.

We are also thankful to the Department of SOC, DIT University, Dehradun, for providing us with the necessary infrastructure and support to carry out this project.

We extend our gratitude to all members of this project team. Without their cooperation, hard work, and relentless dedication, it would have been impossible to make meaningful progress.

**Tribhuvan Singh**  
**Ayush Kumar Singh**  
**Raghav Kashyap**

---

## TABLE OF CONTENTS

| Topic | Page No. |
|---|---:|
| Introduction | 6 |
| Objectives | 9 |
| Tools and Technology Stack | 11 |
| System Architecture | 13 |
| Module Description | 15 |
| Data Flow Diagram | 16 |
| Use Case Diagram | 18 |
| Implementation and Screenshots | 21 |
| Conclusion | 33 |
| Scope for Future Work | 34 |
| References | 35 |

---

## ABSTRACT

The Facial Recognition Attendance System with Anti-Cheating Feature is an automated solution that replaces traditional attendance methods such as paper registers and roll calls. These methods are time-intensive, less accurate, and may allow proxy attendance. The proposed system uses computer vision and deep learning techniques for face detection and recognition, then automatically marks attendance in real time.

This project is developed using Python, OpenCV, TensorFlow/Keras, and MobileNetV2. A camera captures live footage and identifies registered users, then stores attendance records with name, date, and time in a digital database. This results in greater efficiency, time savings, and precise attendance tracking.

One of the key components of this project is the Anti-Cheating Module for examination monitoring. The system detects student head movement using head-pose estimation. If a student turns beyond a permissible angle, the system raises an alert for the invigilator and stores the incident with timestamp and image evidence for future review.

The proposed approach helps avoid proxy attendance, improves examination discipline, lowers manual work, and provides a smart, safe, and trustworthy solution for institutions.

---

## CHAPTER 1 – INTRODUCTION

Attendance is a vital feature of every school, institution, office, and organization. It helps maintain discipline and keeps records of students or staff. In many places, attendance is still taken by hand with registers or roll calls. This old method is time-consuming, labor-intensive, and sometimes facilitates proxy attendance. Paper records can also be difficult to manage.

With the advancement of technology, attendance systems can be made faster and smarter. Facial recognition is one of the most powerful modern technologies. Everyone has unique facial traits, which can be used for identification. A person’s face can be identified by a camera and software, and attendance can be marked automatically.

The project also incorporates Anti-Cheating Technology for monitoring exams. It tracks student head movement by estimating head position. If any student turns their head beyond an authorized angle, the system sends an alarm to the invigilator and stores the event for review.

### 1.1 Key Features
- Automatic attendance marking using face recognition.
- Real-time face detection using a live camera feed.
- High accuracy through a MobileNetV2 deep learning model.
- Prevention of proxy attendance through unique facial traits.
- Contactless operation (no cards, fingerprints, or signatures).
- Digital record keeping with name, date, and time.
- Anti-cheating monitoring using head-movement detection.

### 1.2 Project Description
The system captures live images/video of students or staff, recognizes the face, and matches it with a stored database of registered users. If matched, attendance is automatically marked with name, date, and time.

The anti-cheating module monitors student head movement during examinations. If the head turns beyond a configured threshold, the system sends an alert and records the incident with timestamp and image proof.

The system workflow begins with user registration, where face images are collected and stored for model training. During attendance sessions, the camera recognizes faces in real time and compares them with trained data. If recognized correctly, attendance is marked with name, ID, date, and time.

An admin panel supports adding users, deleting records, retraining the model, and managing attendance data. Reports can be viewed/exported in CSV or Excel format.

---

## CHAPTER 2 – OBJECTIVES

### 2.1 Main Objectives
To build an automated, secure, and efficient attendance system using facial recognition that replaces manual attendance methods, saves time, improves accuracy, and prevents proxy attendance. A parallel objective is examination monitoring through suspicious head-movement detection and invigilator alerts.

### 2.2 Technical Objectives
- Use Python as the primary development language.
- Use OpenCV for face detection, image processing, and live video capture.
- Use MobileNetV2 with TensorFlow/Keras for fast and accurate recognition.
- Store attendance and alerts securely in MySQL.
- Implement head-pose estimation for anti-cheating detection.
- Generate attendance reports in CSV/Excel formats.

### 2.3 Future-Oriented Objectives
- Mobile app for attendance and alert monitoring.
- Better recognition in low light and with masks/glasses.
- Eye-tracking for stronger anti-cheating detection.
- Multi-person detection for large classrooms/exam halls.
- Cloud storage integration for backup and scalability.
- Email/SMS alert integration.
- Extension to access-control use cases.

---

## CHAPTER 3 – TOOLS AND TECHNOLOGY STACK

### Front End
- Streamlit
- HTML/CSS
- Webcam/Camera input

### Back End
- Python
- OpenCV
- TensorFlow/Keras
- MobileNetV2
- NumPy
- Pandas

### Database
- MySQL for users, facial data, attendance logs, and anti-cheating alerts.

### Development & Deployment Tools
- Visual Studio Code
- Postman
- Git & GitHub

---

## CHAPTER 4 – SYSTEM ARCHITECTURE

The system follows a **three-tier architecture**:
1. **Presentation Layer (Front End)**
2. **Application Layer (Backend/Server)**
3. **Data Layer (Database)**

### 4.1 Components Description
- **Presentation Layer:** login, registration, dashboard, reports, alerts, camera interaction.
- **Application Layer:** attendance logic, face detection/recognition, anti-cheating detection, notifications.
- **Data Layer:** secure storage and fast retrieval of users, embeddings, attendance logs, timestamps, and alerts.

### 4.3 File Structure Overview
- `main.py` — application entry point
- `train_model.py` — model training script
- `face_capture.py` — face image collection
- `recognition.py` — real-time recognition and attendance
- `anti_cheat.py` — head-pose monitoring and alerts
- `database.py` — MySQL integration
- `attendance.csv`, `reports.py` — attendance storage/reporting
- `templates/` — UI templates
- `dataset/` — captured face images
- `model/` — trained models and weights

---

## CHAPTER 5 – MODULE DESCRIPTION

1. **Face Collection Module**: captures multiple images per user.
2. **Dataset Preparation Module**: crop, resize, augment images.
3. **Model Training Module**: trains MobileNetV2-based recognizer.
4. **Face Recognition Module**: performs real-time face matching.
5. **Attendance Management Module**: records attendance with timestamp.
6. **Anti-Cheat Module**: detects suspicious head movement.
7. **Alert and Notification Module**: creates/records real-time alerts.

---

## CHAPTER 6 – DATA FLOW DIAGRAM

### 6.0 Context Level (DFD Level 0)
- Student/employee gives face input through webcam.
- System detects and identifies the user.
- Attendance is stored in the attendance database.
- Suspicious movement triggers alerts to invigilator/teacher.
- Admin/teacher reviews reports and manages records.

### 6.1 DFD Level 1
- Webcam captures live stream.
- OpenCV detects face.
- MobileNetV2 model compares detected face with stored records.
- Successful match marks attendance with date/time.
- Records are stored in MySQL.
- Head-pose module monitors movement and triggers alerts.

---

## CHAPTER 7 – USE CASE DIAGRAM

### Actors
1. **Learner (Student)**
   - Mark attendance
   - Face verification
   - View attendance status

2. **Admin/Educator**
   - Register new users
   - Train recognition model
   - View attendance logs
   - Export reports
   - Manage system data

3. **Examiner (Invigilator)**
   - Receive cheating alerts
   - Monitor suspicious activity
   - Review recordings/evidence

---

## CHAPTER 8 – IMPLEMENTATION & SCREENSHOTS

- Augmented Faces
- Capture Faces
- Dataset
- Preprocess Face
- Streamlit App

(Insert implementation screenshots and code snippets in final report formatting.)

---

## CHAPTER 9 – CONCLUSION

The Facial Recognition Attendance System with anti-cheating functionality modernizes traditional attendance workflows by automating attendance capture and reducing manual effort. Real-time face recognition improves speed and accuracy while reducing the risk of proxy attendance.

The anti-cheating module strengthens exam discipline through automated head-movement monitoring and instant invigilator alerts. The system, built with Python, OpenCV, TensorFlow/Keras, and MobileNetV2, is practical for real-time institutional use.

Future improvements such as mobile integration, eye tracking, cloud backup, and improved low-light performance can further increase impact and scalability.

---

## CHAPTER 10 – SCOPE FOR FUTURE WORK

- Mobile app for teachers/administrators.
- Better recognition in low light and with masks/glasses.
- Eye-tracking for stronger anti-cheating detection.
- Multi-person detection for larger environments.
- Cloud storage for backup and scalability.
- Real-time email/SMS alerts.
- Integration with ERP/office systems.
- Faster and more accurate next-gen AI models.
- Extension to physical access-control systems.

---

## REFERENCES

- OpenCV Documentation: https://opencv.org/
- TensorFlow Documentation: https://www.tensorflow.org/
- Keras Documentation: https://keras.io/
- Howard, A. G., et al. “MobileNets: Efficient Convolutional Neural Networks for Mobile Vision Applications,” 2017.
- Sandler, M., et al. “MobileNetV2: Inverted Residuals and Linear Bottlenecks,” CVPR 2018.
- MySQL Documentation: https://www.mysql.com/
- Streamlit Documentation: https://streamlit.io/
- Python Documentation: https://www.python.org/
