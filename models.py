from app import db
from datetime import datetime
import pickle
import base64

class Class(db.Model):
    __tablename__ = 'classes'
    
    class_id = db.Column(db.Integer, primary_key=True)
    class_name = db.Column(db.String(100), nullable=False)
    semester = db.Column(db.String(20), nullable=False)
    section = db.Column(db.String(10), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship with students
    students = db.relationship('Student', backref='class_ref', lazy=True)
    
    def to_dict(self):
        return {
            'class_id': self.class_id,
            'class_name': self.class_name,
            'semester': self.semester,
            'section': self.section
        }

class Student(db.Model):
    __tablename__ = 'students'
    
    student_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    roll_number = db.Column(db.String(20), nullable=False)
    class_id = db.Column(db.Integer, db.ForeignKey('classes.class_id'), nullable=False)
    face_encoding = db.Column(db.Text)  # Base64 encoded face encoding
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def set_face_encoding(self, encoding):
        """Store face encoding as base64 string"""
        if encoding is not None:
            serialized = pickle.dumps(encoding)
            self.face_encoding = base64.b64encode(serialized).decode('utf-8')
    
    def get_face_encoding(self):
        """Retrieve face encoding from base64 string"""
        if self.face_encoding:
            try:
                decoded = base64.b64decode(self.face_encoding.encode('utf-8'))
                return pickle.loads(decoded)
            except:
                return None
        return None
    
    def to_dict(self):
        return {
            'student_id': self.student_id,
            'name': self.name,
            'roll_number': self.roll_number,
            'class_id': self.class_id
        }

class Attendance(db.Model):
    __tablename__ = 'attendance'
    
    attendance_id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.student_id'), nullable=False)
    class_id = db.Column(db.Integer, db.ForeignKey('classes.class_id'), nullable=False)
    date = db.Column(db.Date, default=datetime.utcnow().date)
    status = db.Column(db.String(10), nullable=False)  # 'present' or 'absent'
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    student = db.relationship('Student', backref='attendance_records')
    class_ref = db.relationship('Class', backref='attendance_records')
