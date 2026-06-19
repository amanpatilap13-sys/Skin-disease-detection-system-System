# Skin Disease Detection System 🏥

An advanced, AI-powered web application designed to help users identify potential skin conditions using image processing and deep learning. This project is built with professional standards for medical-tech demonstrations.

## ✨ Features

- **Modern UI/UX**: Clean medical theme, fully responsive design, and smooth animations.
- **AI Prediction**: Leverages a CNN (MobileNetV2 Transfer Learning) to detect conditions like Acne, Eczema, Psoriasis, and Ringworm.
- **Detailed Insights**: View comprehensive information about each disease, including causes, symptoms, and home remedies.
- **Admin Dashboard**: Secure management system to view prediction history and analytics.
- **Medical Disclaimer**: Integrated disclaimer on all results as per healthcare app standards.

## 🛠️ Tech Stack

- **Frontend**: HTML5, CSS3 (Vanilla), JavaScript (ES6+), FontAwesome.
- **Backend**: Python, Flask, SQLite.
- **Machine Learning**: TensorFlow, Keras, NumPy, Pillow.
- **Analytics**: Chart.js.

## 🚀 Setup Instructions

1. **Clone the repository** (or extract the zip):
   ```bash
   cd "Skin Disease detection system"
   ```

2. **Create a Virtual Environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize the Database**:
   ```bash
   python init_db.py
   ```

5. **Generate the ML Model** (if not already present):
   ```bash
   python models/create_mock_model.py
   ```

6. **Run the Application**:
   ```bash
   python app.py
   ```

7. **Access the App**:
   - Open `http://127.0.0.1:5000` in your browser.
   - **Admin Credentials**: 
     - Username: `admin`
     - Password: `admin123`

## 📊 Project Structure

```
├── models/             # ML Model files and generation scripts
├── static/             # CSS, JS, and uploaded images
├── templates/          # HTML templates (Jinja2)
├── utils/              # Database and ML utility functions
├── app.py              # Main Flask application
├── init_db.py          # Database initialization script
└── requirements.txt    # Project dependencies
```

## ⚠️ Disclaimer

*This application is for educational purposes only. It is not intended for medical diagnosis. Always consult a healthcare professional for skin health concerns.*
