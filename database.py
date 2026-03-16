"""
Step 2: Create Database and Table
CMU Course Planner - Mini 3 & Mini 4 Schedule Manager
"""

import sqlite3

# Connect to the database file (creates it if it doesn't exist)
# The database file will be saved as 'schedule.db' in the current directory
conn = sqlite3.connect('schedule.db')

# Create a cursor object
# A cursor is used to execute SQL commands
cur = conn.cursor()

# Create the courses table if it doesn't already exist
# This ensures the code can run multiple times without errors
cur.execute('''
    CREATE TABLE IF NOT EXISTS courses (
        id INTEGER PRIMARY KEY,
        course_code TEXT NOT NULL,
        course_name TEXT NOT NULL,
        instructor TEXT,
        days TEXT,
        start_time TEXT,
        end_time TEXT,
        location TEXT,
        mini TEXT
    )
''')

# Commit the changes to the database file
# Without commit(), the table won't be saved to disk
conn.commit()

print("✓ Database 'schedule.db' created successfully!")
print("✓ Table 'courses' initialized with 9 columns.")
print("✓ Ready for data insertion.")

# Keep the connection open for Step 3
