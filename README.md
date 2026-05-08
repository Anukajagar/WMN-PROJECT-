# Wireless Attendance System using Face Recognition

This project is a modern, automated attendance tracking system built for educational institutions. It uses computer vision to recognize student faces and a decoupled edge-to-cloud architecture to securely transmit attendance data wirelessly to a central database.

![Dashboard Preview](https://via.placeholder.com/800x400.png?text=Smart+Attendance+Dashboard) *(You can replace this with an actual screenshot of the dashboard)*

## 🌟 Key Features
- **Contactless Attendance:** Automatically marks students present using the webcam.
- **Wireless Edge Architecture:** The camera script (`camera_client.py`) runs independently and sends data wirelessly over the network to the central server.
- **Cloud Database Integration:** All attendance logs are securely pushed to MongoDB Atlas.
- **Duplicate Prevention:** Intelligently ignores duplicate face recognitions on the same calendar date.
- **Live Faculty Dashboard:** A premium, dark-mode glassmorphism web interface that updates in real-time.

## 🛠️ Technology Stack
- **AI & Computer Vision:** Python, OpenCV (`cv2`), `face_recognition` (dlib)
- **Web Backend:** Flask API
- **Database:** MongoDB Atlas (via `pymongo`)
- **Frontend:** HTML5, CSS Variables, Vanilla JavaScript (AJAX)

---

## 🚀 How to Setup and Run

### 1. Install Requirements
Make sure you have Python 3.11+ installed. Since this project uses the `face_recognition` library, Windows users **must** install the Visual Studio C++ Build Tools before running the pip install.
```bash
pip install -r requirements.txt
```

### 2. Configure Database
The application connects to a MongoDB Atlas cluster. Ensure your `database.py` contains your valid MongoDB URI.

### 3. Register Students
Before the system can recognize faces, you must enroll students into the system.
```bash
python register_face.py
```
*Follow the terminal prompts to enter the student's name, face the webcam, and press **'s'** to save.*

### 4. Start the Central Web Server
Start the Flask application that hosts the database logic and the Web Dashboard.
```bash
python app.py
```
Open your browser to `http://localhost:5000` to view the Live Attendance Dashboard.

### 5. Start the Wireless Edge Camera
Open a new terminal window and run the camera script. This simulates an edge device (like a Raspberry Pi) at the classroom door.
```bash
python camera_client.py
```
As students walk past the camera, their faces will be recognized, and their attendance will be instantly updated on the web dashboard.

## 📂 Project Structure
```text
/
├── app.py                  # Central Flask web server
├── camera_client.py        # Edge node for face detection and transmission
├── database.py             # MongoDB connection and logic
├── register_face.py        # Utility script to add new faces
├── requirements.txt        # Python dependencies
├── known_faces/            # Directory storing enrolled student images
├── static/                 # CSS and JS files for the dashboard
└── templates/              # HTML layout files (Jinja2)
```
