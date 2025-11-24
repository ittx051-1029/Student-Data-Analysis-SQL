import sqlite3
import random

# 1. Connect to Database (or create if not exists)
conn = sqlite3.connect('university_data.db')
cursor = conn.cursor()

# 2. Create Table (SQL Command)
cursor.execute('''
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        department TEXT NOT NULL,
        semester INTEGER,
        gpa REAL,
        attendance_percentage REAL
    )
''')

# 3. Generate Dummy Data
departments = ['CS', 'EE', 'BBA', 'Math', 'Physics']
names = ['Ali', 'Ahmed', 'Sara', 'Zoya', 'Bilal', 'Hamza', 'Ayesha', 'Fatima', 'Omer', 'Hassan']

print("Inserting data...")

for _ in range(50):  # Inserting 50 random students
    name = random.choice(names)
    dept = random.choice(departments)
    sem = random.randint(1, 8)
    gpa = round(random.uniform(2.0, 4.0), 2)
    attendance = round(random.uniform(60.0, 100.0), 1)

    cursor.execute('''
        INSERT INTO students (name, department, semester, gpa, attendance_percentage)
        VALUES (?, ?, ?, ?, ?)
    ''', (name, dept, sem, gpa, attendance))

# 4. Save and Close
conn.commit()
print("Database created and data inserted successfully!")
conn.close()