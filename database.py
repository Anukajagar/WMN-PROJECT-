from pymongo import MongoClient
from datetime import datetime
import os

# Connect to MongoDB Atlas
MONGO_URI = os.getenv("MONGO_URI", "mongodb+srv://attendance_admin:GvHqs2ftsj465Kbz@attendancecluster.jr8qtxd.mongodb.net/?appName=attendanceCluster")
client = MongoClient(MONGO_URI)

db = client['attendance_system']
attendance_collection = db['students']

def mark_present(student_name):
    """
    Records the student's attendance in the database.
    Prevents duplicate entries for the same student on the same day.
    """
    today_date = datetime.now().strftime("%Y-%m-%d")
    current_time = datetime.now().strftime("%H:%M:%S")

    # Check if student is already marked present today
    existing_record = attendance_collection.find_one({
        "student_name": student_name,
        "date": today_date
    })

    if existing_record:
        return {"status": "already_marked", "message": f"{student_name} is already marked present for today."}

    # Insert new record
    new_record = {
        "student_name": student_name,
        "date": today_date,
        "time": current_time,
        "timestamp": datetime.now()
    }
    
    attendance_collection.insert_one(new_record)
    return {"status": "success", "message": f"Attendance marked for {student_name}."}

def get_all_attendance():
    """
    Fetches all attendance records, sorted by most recent first.
    """
    logs = list(attendance_collection.find({}, {"_id": 0}).sort("timestamp", -1))
    
    # Format logs to handle data inserted manually via test_mongo.py
    formatted_logs = []
    for log in logs:
        # Fallback to current date/time if it was inserted manually without them
        formatted_logs.append({
            "student_name": log.get("student_name") or log.get("name") or "Unknown Student",
            "date": log.get("date", datetime.now().strftime("%Y-%m-%d")),
            "time": log.get("time", "--:--")
        })
        
    return formatted_logs

def clear_all_attendance():
    """
    Deletes all attendance records from the database.
    """
    result = attendance_collection.delete_many({})
    return {"status": "success", "message": f"Cleared {result.deleted_count} records."}
