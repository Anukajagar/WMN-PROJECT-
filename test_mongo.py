from pymongo import MongoClient

# MongoDB Atlas Connection
client = MongoClient("mongodb+srv://attendance_admin:GvHqs2ftsj465Kbz@attendancecluster.jr8qtxd.mongodb.net/?appName=attendanceCluster")

# Create / Connect Database
db = client["attendance_system"]

# Create / Connect Collection
collection = db["students"]

# Sample Data
student = {
    "name": "Anushri",
    "usn": "4XX22CS001",
    "attendance": "Present"
}

# Insert Data
collection.insert_one(student)

print("Data inserted successfully!")