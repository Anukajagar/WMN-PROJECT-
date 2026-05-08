from flask import Flask, render_template, request, jsonify
from database import mark_present, get_all_attendance, clear_all_attendance
import os

app = Flask(__name__)

@app.route('/')
def index():
    """
    Renders the faculty dashboard.
    """
    return render_template('index.html', current_page='dashboard')

@app.route('/students')
def students():
    return render_template('students.html', current_page='students')

@app.route('/settings')
def settings():
    return render_template('settings.html', current_page='settings')

@app.route('/api/attendance', methods=['GET'])
def fetch_attendance():
    """
    API endpoint to fetch all attendance records.
    Used by the frontend to dynamically update the table.
    """
    try:
        logs = get_all_attendance()
        return jsonify({"status": "success", "data": logs}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/api/mark_attendance', methods=['POST'])
def receive_attendance():
    """
    API endpoint to receive attendance from the edge camera client.
    Expects a JSON payload: {"student_name": "John Doe"}
    """
    data = request.get_json()
    
    if not data or 'student_name' not in data:
        return jsonify({"status": "error", "message": "Missing student_name in request payload"}), 400
        
    student_name = data['student_name']
    
    # Mark in database
    result = mark_present(student_name)
    
    return jsonify(result), 200

@app.route('/api/students', methods=['GET'])
def get_students():
    """Returns a list of all registered student names from the known_faces directory."""
    known_faces_dir = "known_faces"
    students = []
    if os.path.exists(known_faces_dir):
        for filename in os.listdir(known_faces_dir):
            if filename.endswith(".jpg") or filename.endswith(".png"):
                name = os.path.splitext(filename)[0]
                students.append(name)
    return jsonify({"status": "success", "students": students}), 200

@app.route('/api/students/delete', methods=['POST'])
def delete_student():
    """Deletes a student's face image."""
    data = request.get_json()
    student_name = data.get('student_name')
    if not student_name:
        return jsonify({"status": "error", "message": "Missing student_name"}), 400
        
    known_faces_dir = "known_faces"
    file_path = os.path.join(known_faces_dir, f"{student_name}.jpg")
    
    if os.path.exists(file_path):
        os.remove(file_path)
        return jsonify({"status": "success", "message": f"Deleted {student_name}"}), 200
    else:
        return jsonify({"status": "error", "message": "Student not found"}), 404

@app.route('/api/database/clear', methods=['POST'])
def clear_database():
    """Clears all attendance logs from the database."""
    result = clear_all_attendance()
    return jsonify(result), 200

if __name__ == '__main__':
    # Run the server on 0.0.0.0 to make it accessible over the local network (Wi-Fi)
    app.run(host='0.0.0.0', port=5000, debug=True)
