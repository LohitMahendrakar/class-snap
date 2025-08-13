import face_recognition
import cv2
import numpy as np
from PIL import Image
import io
import logging

logger = logging.getLogger(__name__)

class FaceRecognitionProcessor:
    
    @staticmethod
    def extract_face_encoding(image_file):
        """
        Extract face encoding from uploaded image file
        Returns the first face encoding found, or None if no face detected
        """
        try:
            # Read image file
            image_data = image_file.read()
            image_file.seek(0)  # Reset file pointer
            
            # Convert to PIL Image
            pil_image = Image.open(io.BytesIO(image_data))
            
            # Convert to RGB if needed
            if pil_image.mode != 'RGB':
                pil_image = pil_image.convert('RGB')
            
            # Convert to numpy array
            image_array = np.array(pil_image)
            
            # Find face locations
            face_locations = face_recognition.face_locations(image_array)
            
            if not face_locations:
                logger.warning("No faces detected in the image")
                return None
            
            # Get face encodings
            face_encodings = face_recognition.face_encodings(image_array, face_locations)
            
            if face_encodings:
                logger.info(f"Successfully extracted face encoding from image")
                return face_encodings[0]
            else:
                logger.warning("Could not encode face from detected face location")
                return None
                
        except Exception as e:
            logger.error(f"Error extracting face encoding: {str(e)}")
            return None
    
    @staticmethod
    def recognize_faces_in_image(image_file, known_encodings, tolerance=0.6):
        """
        Recognize faces in uploaded image against known encodings
        Returns list of matched student IDs
        """
        try:
            # Read image file
            image_data = image_file.read()
            image_file.seek(0)  # Reset file pointer
            
            # Convert to PIL Image
            pil_image = Image.open(io.BytesIO(image_data))
            
            # Convert to RGB if needed
            if pil_image.mode != 'RGB':
                pil_image = pil_image.convert('RGB')
            
            # Convert to numpy array
            image_array = np.array(pil_image)
            
            # Find face locations and encodings
            face_locations = face_recognition.face_locations(image_array)
            face_encodings = face_recognition.face_encodings(image_array, face_locations)
            
            logger.info(f"Found {len(face_encodings)} faces in attendance image")
            
            recognized_students = []
            
            # Compare each face with known encodings
            for face_encoding in face_encodings:
                matches = face_recognition.compare_faces(
                    [enc for enc, _ in known_encodings], 
                    face_encoding, 
                    tolerance=tolerance
                )
                
                # Find the best match
                face_distances = face_recognition.face_distance(
                    [enc for enc, _ in known_encodings], 
                    face_encoding
                )
                
                best_match_index = np.argmin(face_distances)
                
                if matches[best_match_index]:
                    student_id = known_encodings[best_match_index][1]
                    if student_id not in recognized_students:
                        recognized_students.append(student_id)
                        logger.info(f"Recognized student ID: {student_id}")
            
            return recognized_students
            
        except Exception as e:
            logger.error(f"Error in face recognition: {str(e)}")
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
