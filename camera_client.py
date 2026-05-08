import cv2
import face_recognition
import numpy as np
import os
import requests
import time

SERVER_URL = "http://localhost:5000/api/mark_attendance"
KNOWN_FACES_DIR = "known_faces"

def load_known_faces():
    """
    Loads all images in the KNOWN_FACES_DIR and extracts their face encodings.
    """
    known_face_encodings = []
    known_face_names = []
    
    if not os.path.exists(KNOWN_FACES_DIR):
        print(f"[WARNING] Directory '{KNOWN_FACES_DIR}' not found. Please run register_face.py first.")
        return known_face_encodings, known_face_names

    print("[INFO] Loading known faces...")
    for filename in os.listdir(KNOWN_FACES_DIR):
        if filename.endswith(".jpg") or filename.endswith(".png"):
            filepath = os.path.join(KNOWN_FACES_DIR, filename)
            # Use the filename (without extension) as the student name
            name = os.path.splitext(filename)[0]
            
            image = face_recognition.load_image_file(filepath)
            encodings = face_recognition.face_encodings(image)
            
            if encodings:
                known_face_encodings.append(encodings[0])
                known_face_names.append(name)
                print(f"Loaded: {name}")
            else:
                print(f"[WARNING] No face found in {filepath}. Skipping.")
                
    return known_face_encodings, known_face_names

def run_camera():
    known_face_encodings, known_face_names = load_known_faces()
    
    if not known_face_encodings:
        print("[ERROR] No known faces loaded. Exiting.")
        return

    # Track who has been marked during this session to avoid spamming the server
    session_marked_names = set()

    video_capture = cv2.VideoCapture(0)
    print("\n[INFO] Starting Attendance Camera...")
    print("[INFO] Press 'q' to quit.")

    while True:
        ret, frame = video_capture.read()
        if not ret:
            break

        # Resize frame of video to 1/4 size for faster face recognition processing
        small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
        
        # Convert the image from BGR color (which OpenCV uses) to RGB color (which face_recognition uses)
        rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

        # Find all the faces and face encodings in the current frame of video
        face_locations = face_recognition.face_locations(rgb_small_frame)
        face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

        for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
            # See if the face is a match for the known face(s)
            matches = face_recognition.compare_faces(known_face_encodings, face_encoding, tolerance=0.5)
            name = "Unknown"

            # Use the known face with the smallest distance to the new face
            face_distances = face_recognition.face_distance(known_face_encodings, face_encoding)
            if len(face_distances) > 0:
                best_match_index = np.argmin(face_distances)
                if matches[best_match_index]:
                    name = known_face_names[best_match_index]

            # Scale back up face locations since the frame we detected in was scaled to 1/4 size
            top *= 4
            right *= 4
            bottom *= 4
            left *= 4

            # Draw a box around the face
            color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
            cv2.rectangle(frame, (left, top), (right, bottom), color, 2)

            # Draw a label with a name below the face
            cv2.rectangle(frame, (left, bottom - 35), (right, bottom), color, cv2.FILLED)
            font = cv2.FONT_HERSHEY_DUPLEX
            cv2.putText(frame, name, (left + 6, bottom - 6), font, 0.8, (255, 255, 255), 1)

            # If a known person is recognized, send attendance over Wi-Fi
            if name != "Unknown" and name not in session_marked_names:
                try:
                    payload = {"student_name": name}
                    response = requests.post(SERVER_URL, json=payload, timeout=2)
                    
                    if response.status_code == 200:
                        data = response.json()
                        if data.get("status") == "success":
                            print(f"[SUCCESS] Attendance marked remotely for {name}.")
                        elif data.get("status") == "already_marked":
                            print(f"[INFO] {name} already marked for today on server.")
                    else:
                        print(f"[ERROR] Server returned {response.status_code}")
                        
                    # Add to session list so we don't spam the endpoint for this run
                    session_marked_names.add(name)
                except requests.exceptions.RequestException as e:
                    print(f"[ERROR] Failed to send data to server: {e}")
                    # Remove from set if failed, so it can try again next frame
                    session_marked_names.discard(name)

        # Display the resulting image
        cv2.imshow('Wireless Attendance Node', frame)

        # Hit 'q' on the keyboard to quit!
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    video_capture.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    run_camera()
