"""
Step 3: Insert Sample Data
Add all 10 course rows from Mini 3 and Mini 4
"""

import sqlite3

# Connect to the existing database
conn = sqlite3.connect('schedule.db')
cur = conn.cursor()

# Sample data: all 10 course rows (Mini 3 + Mini 4)
# Format: (course_code, course_name, instructor, days, start_time, end_time, location, mini)
sample_courses = [
    # Mini 3 Courses (5 courses)
    ("45885", "Data Visualization", "Benjamin Collier", "M W", "10:00", "11:45", "TEP 2112", "Mini 3"),
    ("15113", "Coding w AI", "Michael Taylor", "M W", "12:30", "1:50", "DH A302", "Mini 3"),
    ("45710", "Managerial Economics", "Aniko Oery", "M W", "2:00", "3:45", "TEP 2110", "Mini 3"),
    ("45751", "Optimization", "Javier Pena", "T Th", "2:00", "3:45", "TEP 2110", "Mini 3"),
    ("45807", "Commclzn & Innv Strg", "Patrick Colletti", "T Th", "4:00", "5:50", "TEP 2112", "Mini 3"),
    
    # Mini 4 Courses (5 course rows, including Coding w AI)
    ("15113", "Coding w AI", "Michael Taylor", "M W", "12:30", "1:50", "DH A302", "Mini 4"),
    ("45711", "Global Economics", "Ariel Zetlin-Jones", "T Th", "10:00", "11:45", "TEP 2111", "Mini 4"),
    ("45833", "New Product Managemn", "Minkyung Kim", "M W", "2:00", "3:45", "TEP 2112", "Mini 4"),
    ("45741", "Mng Netwks & Orgnztn", "Brandy Aven", "T Th", "2:00", "3:45", "TEP 2202", "Mini 4"),
    ("45752", "Statistical Dec Makg", "Dennis Epple", "M W", "4:00", "5:45", "TEP 2110", "Mini 4"),
]

# Use executemany() to insert multiple rows at once
# The ? placeholders prevent SQL injection attacks
# Each ? corresponds to one column value in the same order
cur.executemany('''
    INSERT INTO courses (course_code, course_name, instructor, days, start_time, end_time, location, mini)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
''', sample_courses)

# Commit the changes to save them to disk
# Without commit(), the data won't be permanently stored
conn.commit()

print("✓ Successfully inserted 10 course rows into the database:")
print("  - Mini 3: 5 courses")
print("  - Mini 4: 5 courses")
print(f"✓ Total rows inserted: {cur.rowcount}")

conn.close()
