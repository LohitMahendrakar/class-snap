"""
Simplified face recognition utilities for ClassSnap
This version provides a mock implementation for development without requiring complex dependencies
"""
import logging
import random

logger = logging.getLogger(__name__)

class FaceRecognitionProcessor:
    
    @staticmethod
    def extract_face_encoding(image_file):
        """
        Mock face encoding extraction for development
        Returns a simple encoding representation
        """
        try:
            # Read image file to validate it's an image
            image_data = image_file.read()
            image_file.seek(0)  # Reset file pointer
            
            if len(image_data) == 0:
                logger.warning("Empty image file")
                return None
            
            # Mock face encoding - in real implementation this would be face_recognition.face_encodings()
            logger.info(f"Successfully extracted mock face encoding from image")
            # Return a simple mock encoding (list of 128 numbers)
            mock_encoding = [random.random() for _ in range(128)]
            return mock_encoding
                
        except Exception as e:
            logger.error(f"Error extracting face encoding: {str(e)}")
            return None
    
    @staticmethod
    def recognize_faces_in_image(image_file, known_encodings, tolerance=0.6):
        """
        Mock face recognition for development
        Returns a random selection of student IDs to simulate recognition
        """
        try:
            # Read image file to validate it
            image_data = image_file.read()
            image_file.seek(0)  # Reset file pointer
            
            if len(image_data) == 0:
                logger.warning("Empty image file")
                return []
            
            logger.info(f"Mock processing attendance image with {len(known_encodings)} known faces")
            
            # Mock recognition - randomly select 60-80% of students as present
            total_students = len(known_encodings)
            if total_students == 0:
                return []
            
            # Simulate realistic attendance (60-80% present)
            present_percentage = random.uniform(0.6, 0.8)
            num_present = max(1, int(total_students * present_percentage))
            
            # Randomly select students as present
            recognized_students = random.sample(
                [student_id for _, student_id in known_encodings], 
                min(num_present, total_students)
            )
            
            logger.info(f"Mock recognition identified {len(recognized_students)} students")
            return recognized_students
            
        except Exception as e:
            logger.error(f"Error in mock face recognition: {str(e)}")
            return []

    @staticmethod
    def validate_image_file(file):
        """
        Validate that the uploaded file is a valid image
        """
        if not file:
            return False, "No file uploaded"
        
        if file.filename == '':
            return False, "No file selected"
        
        # Check file extension
        allowed_extensions = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'webp'}
        file_ext = file.filename.lower().split('.')[-1] if '.' in file.filename else ''
        
        if file_ext not in allowed_extensions:
            return False, f"File type .{file_ext} not allowed. Use: {', '.join(allowed_extensions)}"
        
        # Check file size (limit to 10MB)
        file.seek(0, 2)  # Seek to end
        file_size = file.tell()
        file.seek(0)  # Reset to beginning
        
        if file_size > 10 * 1024 * 1024:  # 10MB
            return False, "File size too large. Maximum 10MB allowed."
        
        return True, "Valid image file"