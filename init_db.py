import sqlite3
import os
from werkzeug.security import generate_password_hash

def init_db():
    db_path = 'database.db'
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Admins table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS admins (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
    ''')

    # Disease Info table with expanded details
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS disease_info (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL,
        description TEXT,
        causes TEXT,
        symptoms TEXT,
        precautions TEXT,
        home_remedies TEXT,
        treatments TEXT,
        doctor_type TEXT,
        when_to_consult TEXT
    )
    ''')

    # Insert default admin if not exists
    cursor.execute("SELECT * FROM admins WHERE username='admin'")
    if not cursor.fetchone():
        hashed_pw = generate_password_hash('admin123')
        cursor.execute("INSERT INTO admins (username, password) VALUES (?, ?)", ('admin', hashed_pw))

    # Detailed disease data
    diseases = [
        ('Acne', 
         'Acne is a skin condition that occurs when your hair follicles become plugged with oil and dead skin cells.',
         'Excess oil production, clogged hair follicles, bacteria, and hormonal changes.',
         'Whiteheads, blackheads, red bumps (papules), and pimples (pustules).',
         'Wash your face twice daily with a mild cleanser and avoid touching your face.',
         'Honey mask, tea tree oil, and maintaining a low-glycemic diet.',
         'Topical retinoids, Benzoyl peroxide, Salicylic acid, or antibiotics.',
         'Dermatologist',
         'If acne is deep, painful, or leaving scars.'),
        
        ('Eczema',
         'Eczema (Atopic Dermatitis) is a condition that makes your skin red, itchy, and inflamed.',
         'Genetics, environmental triggers (soaps, pollen), and immune system overactivity.',
         'Dry skin, intense itching, red patches, and small raised bumps.',
         'Use fragrance-free moisturizers, take lukewarm baths, and wear soft fabrics like cotton.',
         'Oatmeal baths, coconut oil, and aloe vera gel.',
         'Corticosteroid creams, calcineurin inhibitors, or antihistamines to reduce itching.',
         'Dermatologist or Allergist',
         'If the itching prevents sleep or if the skin looks infected (pus, yellow crusts).'),

        ('Psoriasis',
         'Psoriasis is a chronic autoimmune condition that speeds up the growth cycle of skin cells.',
         'Immune system attacking healthy skin cells by mistake, often triggered by stress or infections.',
         'Thick red patches with silvery scales, dry cracked skin, and itching or burning.',
         'Keep skin hydrated, manage stress, avoid smoking, and get moderate sunlight.',
         'Epsom salt baths, aloe vera, and omega-3 fatty acid supplements.',
         'Phototherapy, Coal Tar, Topical Corticosteroids, or Retinoids (Tazorac).',
         'Dermatologist / Rheumatologist',
         'If it causes joint pain or covers large areas of the body.'),

        ('Ringworm',
         'Ringworm is a highly contagious fungal infection that appears as a circular rash.',
         'Fungal organisms (dermatophytes) spread through skin contact or contaminated objects.',
         'Red, itchy, scaly ring-shaped patch with clearer skin in the middle.',
         'Keep the infected area clean and dry, change socks/underwear daily, and don\'t share towels.',
         'Garlic paste, apple cider vinegar, or tea tree oil (diluted).',
         'Over-the-counter antifungal creams (Clotrimazole, Terbinafine, or Ketoconazole).',
         'General Practitioner or Dermatologist',
         'If the rash spreads or doesn\'t improve after 2 weeks of OTC treatment.'),

        ('Healthy Skin',
         'Your skin appears to be in an optimal, healthy state without active infections.',
         'Good genetics, consistent skincare, balanced diet, and hydration.',
         'Smooth texture, even tone, and adequate moisture levels.',
         'Wear SPF 30+ daily, stay hydrated, and use a gentle moisturizer.',
         'Eat antioxidant-rich foods like berries and leafy greens.',
         'No medical treatment required. Maintain your routine.',
         'General Skincare Professional',
         'Consult for annual mole checks or preventative skincare advice.')
    ]

    for d in diseases:
        # Check if disease exists, if so drop and recreate to update schema easily in dev
        # In production we would use migrations, but for this demo overwrite is cleaner
        cursor.execute("DELETE FROM disease_info WHERE name=?", (d[0],))
        cursor.execute('''
        INSERT INTO disease_info (name, description, causes, symptoms, precautions, home_remedies, treatments, doctor_type, when_to_consult)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', d)

    conn.commit()
    conn.close()
    print("Database updated with detailed medical information.")

if __name__ == '__main__':
    init_db()
