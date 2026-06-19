import sqlite3

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

def get_disease_info(disease_name):
    conn = get_db_connection()
    disease = conn.execute('SELECT * FROM disease_info WHERE name = ?', (disease_name,)).fetchone()
    conn.close()
    return disease

def save_prediction(disease_name, confidence, image_path):
    conn = get_db_connection()
    conn.execute('INSERT INTO predictions (disease_name, confidence, image_path) VALUES (?, ?, ?)',
                 (disease_name, confidence, image_path))
    conn.commit()
    conn.close()

def get_all_predictions():
    conn = get_db_connection()
    predictions = conn.execute('SELECT * FROM predictions ORDER BY timestamp DESC').fetchall()
    conn.close()
    return predictions

def delete_prediction(prediction_id):
    conn = get_db_connection()
    conn.execute('DELETE FROM predictions WHERE id = ?', (prediction_id,))
    conn.commit()
    conn.close()

def get_stats():
    conn = get_db_connection()
    stats = conn.execute('SELECT disease_name, COUNT(*) as count FROM predictions GROUP BY disease_name').fetchall()
    total_predictions = conn.execute('SELECT COUNT(*) FROM predictions').fetchone()[0]
    conn.close()
    return stats, total_predictions
