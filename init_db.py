import sqlite3
import os

# 1. Create the 'database' folder if it doesn't exist
if not os.path.exists('database'):
    os.makedirs('database')

# 2. Connect to (or create) the database file
# 'connect' creates the file automatically if it's missing
connection = sqlite3.connect('database/school.db')
cursor = connection.cursor()

# 3. Create the table structure (The Schema)
# Use 'IF NOT EXISTS' so it doesn't crash if you run this twice
cursor.execute('''
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    attendance_pct REAL,
    grade TEXT,
    club TEXT
)
''')

# 4. Add your data! 
# IMPORTANT: The 'name' here must match the filename in your known_faces folder!
# If your photo is 'Amrit.jpg', the name here must be 'Amrit'.
student_data = [
    ('Amrit', 98.5, 'A+', 'Coding Club'),
    ('Rahul', 85.0, 'B', 'Music Society'),
    ('Sneha', 92.0, 'A', 'Robotics')
]

# 5. Insert the data into the table
cursor.executemany('''
INSERT OR IGNORE INTO students (name, attendance_pct, grade, club) 
VALUES (?, ?, ?, ?)
''', student_data)

# 6. Save (Commit) and Close
connection.commit()
connection.close()

print("Success: Database 'school.db' created in the 'database' folder!")