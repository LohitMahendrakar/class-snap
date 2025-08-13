from flask import render_template, request, jsonify
from app import app, db
from models import Class, Student, Attendance
from face_recognition_utils_simple import FaceRecognitionProcessor
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

@app.route('/')
def index():
    """Render the main application page"""
    return render_template('index.html')

@app.route('/classes', methods=['GET'])
def get_classes():
    """API endpoint to get all available classes"""
    try:
        classes = Class.query.all()
        classes_data = []
        
        for class_obj in classes:
            class_dict = class_obj.to_dict()
            # Add student count
            student_count = Student.query.filter_by(class_id=class_obj.class_id).count()
            class_dict['student_count'] = student_count
            classes_data.append(class_dict)
        
        logger.info(f"Retrieved {len(classes_data)} classes")
        return jsonify({
            'success': True,
            'classes': classes_data
        })
        
    except Exception as e:
        logger.error(f"Error retrieving classes: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Failed to retrieve classes'
        }), 500

@app.route('/attendance', methods=['POST'])
def process_attendance():
    """API endpoint to process attendance photo"""
    try:
        # Validate input
        if 'class_id' not in request.form:
            return jsonify({
                'success': False,
                'error': 'class_id is required'
            }), 400
        
        if 'photo' not in request.files:
            return jsonify({
                'success': False,
                'error': 'photo file is required'
            }), 400
        
        class_id = int(request.form['class_id'])
        photo_file = request.files['photo']
        
        # Validate image file
        is_valid, message = FaceRecognitionProcessor.validate_image_file(photo_file)
        if not is_valid:
            return jsonify({
                'success': False,
                'error': message
            }), 400
        
        # Check if class exists
        class_obj = Class.query.get(class_id)
        if not class_obj:
            return jsonify({
                'success': False,
                'error': 'Class not found'
            }), 404
        
        # Get all students in the class with face encodings
        students = Student.query.filter_by(class_id=class_id).all()
        
        if not students:
            return jsonify({
                'success': False,
                'error': 'No students found in this class'
            }), 404
        
        # Prepare known encodings
        known_encodings = []
        students_with_encodings = []
        
        for student in students:
            encoding = student.get_face_encoding()
            if encoding is not None:
                known_encodings.append((encoding, student.student_id))
                students_with_encodings.append(student)
        
        if not known_encodings:
            return jsonify({
                'success': False,
                'error': 'No students have face encodings registered in this class'
            }), 404
        
        logger.info(f"Processing attendance for class {class_id} with {len(known_encodings)} registered faces")
        
        # Perform face recognition
        recognized_student_ids = FaceRecognitionProcessor.recognize_faces_in_image(
            photo_file, known_encodings
        )
        
        # Separate present and absent students
        present_students = []
        absent_students = []
        
        for student in students_with_encodings:
            if student.student_id in recognized_student_ids:
                present_students.append(student.roll_number)
            else:
                absent_students.append(student.roll_number)
        
        # Record attendance in database
        today = datetime.utcnow().date()
        
        for student in students_with_encodings:
            status = 'present' if student.student_id in recognized_student_ids else 'absent'
            
            # Check if attendance already recorded today
            existing_attendance = Attendance.query.filter_by(
                student_id=student.student_id,
                class_id=class_id,
                date=today
            ).first()
            
            if existing_attendance:
                # Update existing record
                existing_attendance.status = status
                existing_attendance.timestamp = datetime.utcnow()
            else:
                # Create new record
                attendance_record = Attendance(
                    student_id=student.student_id,
                    class_id=class_id,
                    status=status,
                    date=today
                )
                db.session.add(attendance_record)
        
        db.session.commit()
        
        logger.info(f"Attendance processed: {len(present_students)} present, {len(absent_students)} absent")
        
        return jsonify({
            'success': True,
            'present': present_students,
            'absent': absent_students,
            'total_processed': len(students_with_encodings)
        })
        
    except ValueError as e:
        logger.error(f"Invalid class_id: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Invalid class_id format'
        }), 400
        
    except Exception as e:
        logger.error(f"Error processing attendance: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Failed to process attendance. Please try again.'
        }), 500

@app.route('/add_class', methods=['POST'])
def add_class():
    """API endpoint to add a new class"""
    try:
        data = request.get_json()
        
        required_fields = ['class_name', 'semester', 'section']
        for field in required_fields:
            if field not in data:
                return jsonify({
                    'success': False,
                    'error': f'{field} is required'
                }), 400
        
        new_class = Class(
            class_name=data['class_name'],
            semester=data['semester'],
            section=data['section']
        )
        
        db.session.add(new_class)
        db.session.commit()
        
        logger.info(f"New class added: {data['class_name']}")
        
        return jsonify({
            'success': True,
            'class': new_class.to_dict()
        })
        
    except Exception as e:
        logger.error(f"Error adding class: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Failed to add class'
        }), 500

@app.route('/add_student', methods=['POST'])
def add_student():
    """API endpoint to add a new student with face encoding"""
    try:
        # Validate input
        required_fields = ['name', 'roll_number', 'class_id']
        for field in required_fields:
            if field not in request.form:
                return jsonify({
                    'success': False,
                    'error': f'{field} is required'
                }), 400
        
        if 'photo' not in request.files:
            return jsonify({
                'success': False,
                'error': 'photo file is required'
            }), 400
        
        name = request.form['name']
        roll_number = request.form['roll_number']
        class_id = int(request.form['class_id'])
        photo_file = request.files['photo']
        
        # Validate image file
        is_valid, message = FaceRecognitionProcessor.validate_image_file(photo_file)
        if not is_valid:
            return jsonify({
                'success': False,
                'error': message
            }), 400
        
        # Check if class exists
        class_obj = Class.query.get(class_id)
        if not class_obj:
            return jsonify({
                'success': False,
                'error': 'Class not found'
            }), 404
        
        # Extract face encoding from photo
        face_encoding = FaceRecognitionProcessor.extract_face_encoding(photo_file)
        if face_encoding is None:
            return jsonify({
                'success': False,
                'error': 'No face detected in the photo. Please upload a clear photo with a visible face.'
            }), 400
        
        # Create new student
        new_student = Student(
            name=name,
            roll_number=roll_number,
            class_id=class_id
        )
        new_student.set_face_encoding(face_encoding)
        
        db.session.add(new_student)
        db.session.commit()
        
        logger.info(f"New student added: {name} (Roll: {roll_number})")
        
        return jsonify({
            'success': True,
            'student': new_student.to_dict()
        })
        
    except ValueError as e:
        logger.error(f"Invalid class_id: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Invalid class_id format'
        }), 400
        
    except Exception as e:
        logger.error(f"Error adding student: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Failed to add student'
        }), 500
