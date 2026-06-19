from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
from werkzeug.utils import secure_filename
from werkzeug.security import check_password_hash
import os
from utils.db_helper import (get_disease_info, save_prediction, get_all_predictions, 
                             delete_prediction, get_stats, get_db_connection)
from utils.image_processing import predict_disease

app = Flask(__name__)
app.secret_key = 'supersecretkey'
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB limit

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# --- Routes ---

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    if file:
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        disease_name, confidence = predict_disease(filepath)
        save_prediction(disease_name, confidence, filepath)
        
        return jsonify({
            'disease': disease_name,
            'confidence': f"{confidence:.2f}",
            'image_url': url_for('static', filename=f'uploads/{filename}')
        })

@app.route('/disease/<name>')
def disease_detail(name):
    disease = get_disease_info(name)
    if disease:
        return jsonify(dict(disease))
    return jsonify({'error': 'Disease not found'}), 404

# --- Admin Routes ---

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = get_db_connection()
        admin = conn.execute('SELECT * FROM admins WHERE username = ?', (username,)).fetchone()
        conn.close()
        
        if admin and check_password_hash(admin['password'], password):
            session['admin_logged_in'] = True
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid credentials')
            
    return render_template('admin_login.html')

@app.route('/admin/dashboard')
def admin_dashboard():
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    
    predictions = get_all_predictions()
    stats, total = get_stats()
    return render_template('admin_dashboard.html', predictions=predictions, stats=stats, total=total)

@app.route('/admin/delete/<int:id>', methods=['POST'])
def delete_record(id):
    if not session.get('admin_logged_in'):
        return jsonify({'error': 'Unauthorized'}), 403
    delete_prediction(id)
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/logout')
def logout():
    session.pop('admin_logged_in', None)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)
