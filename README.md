# 📸 ClassSnap – Automated Attendance System

ClassSnap is a **mobile-friendly Flask web application** that automates classroom attendance using **facial recognition**.  
Teachers can simply snap a photo of the class, and the app will identify present and absent students instantly.  

---

## ✨ Features
- **📱 Mobile-First Design** – Works seamlessly on smartphones and tablets  
- **📷 Camera Integration** – Capture attendance photos directly from your device  
- **🧠 Facial Recognition** – Automatically identifies students from classroom images  
- **⚡ Real-Time Results** – Instantly shows present & absent students  
- **🏫 Multi-Class Support** – Separate databases for different semesters/classes  
- **🌙 Dark Theme** – Eye-friendly interface using Bootstrap’s dark mode  

---

## 🚀 Quick Start

### 1️⃣ Run the Application
```bash
python database_init.py
python main.py
2️⃣ Access the App
Open http://localhost:5000 in your browser

Or use your Replit deployment URL if hosted online

🗂 Project Structure
csharp
Copy
Edit
ClassSnap/
│── static/           # CSS, JS, and assets
│── templates/        # HTML templates
│── database_init.py  # Initializes student databases
│── main.py           # Main Flask server
│── README.md         # Project documentation
📌 Tech Stack
Frontend: HTML5, CSS3, Bootstrap (Dark Mode)

Backend: Python Flask

Database: SQLite

Other: OpenCV (Facial Recognition), Mobile Camera API

