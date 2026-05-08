import cv2
import os

# Create the directory if it doesn't exist
os.makedirs("known_faces", exist_ok=True)

def register_student():
    student_name = input("Enter the student's full name (e.g., rajeev S): ").strip()
    if not student_name:
        print("Name cannot be empty. Exiting.")
        return

    # Initialize the webcam
    video_capture = cv2.VideoCapture(0)

    print("\n[INFO] Starting camera...")
    print("[INFO] Position your face in the center of the frame.")
    print("[INFO] Press 's' to take a snapshot and save.")
    print("[INFO] Press 'q' to quit without saving.")

    while True:
        ret, frame = video_capture.read()
        if not ret:
            print("[ERROR] Failed to grab frame.")
            break

        # Display the frame
        cv2.imshow('Register Face - Press s to Save', frame)

        # Wait for key press
        key = cv2.waitKey(1) & 0xFF

        if key == ord('s'):
            # Save the image
            filepath = os.path.join("known_faces", f"{student_name}.jpg")
            cv2.imwrite(filepath, frame)
            print(f"\n[SUCCESS] Successfully saved {filepath}")
            break
        elif key == ord('q'):
            print("\n[INFO] Exiting without saving.")
            break

    # Release the webcam and close windows
    video_capture.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    register_student()
