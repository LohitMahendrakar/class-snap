# ClassSnap - Automated Attendance System

## Overview

ClassSnap is a Flask-based web application that automates classroom attendance using facial recognition technology. The system allows instructors to take a photo of their classroom and automatically identify students present, streamlining the attendance tracking process. Students are enrolled in classes with their facial data, and the system processes classroom photos to mark attendance in real-time.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Single Page Application (SPA)**: HTML template with vanilla JavaScript for dynamic interactions
- **Mobile-First Design**: CSS optimized for mobile devices with responsive Bootstrap framework
- **Camera Integration**: Native browser camera API for photo capture functionality
- **Real-time UI Updates**: JavaScript handles dynamic class loading, photo preview, and attendance results display

### Backend Architecture
- **Flask Web Framework**: Lightweight Python web server handling HTTP requests and responses
- **MVC Pattern**: Separation of concerns with models (database), views (templates), and controllers (routes)
- **RESTful API Design**: JSON-based endpoints for class retrieval and attendance processing
- **Modular Structure**: Separate modules for face recognition utilities, database models, and route handlers

### Data Storage
- **SQLite Database**: File-based database for development and small-scale deployment
- **SQLAlchemy ORM**: Object-relational mapping for database operations with model-based approach
- **Face Encoding Storage**: Binary facial recognition data stored as base64-encoded strings in database
- **Schema Design**: Three main entities - Classes, Students, and Attendance with proper foreign key relationships

### Face Recognition System
- **Face Recognition Library**: Python face_recognition library for encoding and comparing facial features
- **OpenCV Integration**: Computer vision processing for image manipulation and face detection
- **Encoding Pipeline**: Extract face encodings from uploaded photos and store for future comparison
- **Batch Processing**: Capability to process multiple faces in a single classroom photo

### Authentication & Security
- **Session Management**: Flask session handling with configurable secret keys
- **Environment Configuration**: Secure configuration through environment variables
- **File Upload Security**: Image file validation and processing safeguards

## External Dependencies

### Core Libraries
- **Flask**: Web framework for HTTP handling and templating
- **SQLAlchemy**: Database ORM and connection management
- **face_recognition**: Facial recognition and encoding library
- **OpenCV (cv2)**: Computer vision and image processing
- **Pillow (PIL)**: Python image manipulation library
- **NumPy**: Numerical computing for image array operations

### Frontend Dependencies
- **Bootstrap**: CSS framework for responsive design with dark theme support
- **Font Awesome**: Icon library for user interface elements
- **Native Browser APIs**: Camera access and file handling capabilities

### Database
- **SQLite**: Embedded database engine (can be migrated to PostgreSQL for production)

### Development Tools
- **Python Logging**: Built-in logging system for debugging and monitoring
- **Pickle**: Python serialization for storing face encoding objects
- **Base64**: Encoding for storing binary data in text database fields