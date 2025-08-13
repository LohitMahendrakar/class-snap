"""
Database initialization script for ClassSnap
Run this script to set up sample data for testing
"""

from app import app, db
from models import Class, Student
from face_recognition_utils_simple import FaceRecognitionProcessor
import os
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def init_sample_data():
    """Initialize database with sample classes and students"""
    
    with app.app_context():
        try:
            # Clear existing data
            db.drop_all()
            db.create_all()
            
            # Create sample classes
            classes = [
                Class(class_name="Computer Science 101", semester="Fall 2024", section="A"),
                Class(class_name="Mathematics 201", semester="Fall 2024", section="B"),
                Class(class_name="Physics 150", semester="Fall 2024", section="A"),
            ]
            
            for class_obj in classes:
                db.session.add(class_obj)
            
            db.session.commit()
            logger.info(f"Created {len(classes)} sample classes")
            
            # Create sample students (without face encodings for now)
            students_data = [
                # CS 101 students
                {"name": "Alice Johnson", "roll_number": "CS101", "class_id": 1},
                {"name": "Bob Smith", "roll_number": "CS102", "class_id": 1},
                {"name": "Charlie Brown", "roll_number": "CS103", "class_id": 1},
                {"name": "Diana Prince", "roll_number": "CS104", "class_id": 1},
                {"name": "Eve Wilson", "roll_number": "CS105", "class_id": 1},
                
                # Math 201 students
                {"name": "Frank Miller", "roll_number": "MATH201", "class_id": 2},
                {"name": "Grace Lee", "roll_number": "MATH202", "class_id": 2},
                {"name": "Henry Davis", "roll_number": "MATH203", "class_id": 2},
                {"name": "Ivy Chen", "roll_number": "MATH204", "class_id": 2},
                
                # Physics 150 students
                {"name": "Jack Thompson", "roll_number": "PHYS101", "class_id": 3},
                {"name": "Kate Rodriguez", "roll_number": "PHYS102", "class_id": 3},
                {"name": "Liam O'Connor", "roll_number": "PHYS103", "class_id": 3},
            ]
            
            for student_data in students_data:
                student = Student(**student_data)
                db.session.add(student)
            
            db.session.commit()
            logger.info(f"Created {len(students_data)} sample students")
            
            print("\n" + "="*50)
            print("ClassSnap Database Initialized Successfully!")
            print("="*50)
            print("\nSample classes created:")
            for class_obj in classes:
                student_count = Student.query.filter_by(class_id=class_obj.class_id).count()
                print(f"  - {class_obj.class_name} ({class_obj.semester}, Section {class_obj.section}) - {student_count} students")
            
            print(f"\nTotal students: {len(students_data)}")
            print("\nTo add face encodings for students, use the '/add_student' API endpoint")
            print("or upload photos through the web interface.")
            print("\nThe application is ready to use!")
            print("Run 'python main.py' to start the server.")
            
        except Exception as e:
            logger.error(f"Error initializing database: {str(e)}")
            db.session.rollback()
            raise

if __name__ == "__main__":
    init_sample_data()
