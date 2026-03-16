# CMU Course Planner — Mini 3 & Mini 4 Schedule Manager

## Overview

**What it tracks:** A personal course schedule manager for tracking all courses from CMU Spring 2026 (Mini 3 & Mini 4), including course details, instructors, class times, and locations.

**Why I chose it:** As an MBA student at CMU, managing a complex course schedule across two mini semesters is essential. This app helps organize courses, track when they meet, and quickly filter by day to see which classes happen on Mondays/Wednesdays vs. Tuesdays/Thursdays.

---

## Database Schema

**Table: `courses`**

| Column | Type | Description |
|--------|------|-------------|
| `id` | INTEGER PRIMARY KEY | Unique identifier (auto-increment) |
| `course_code` | TEXT NOT NULL | Course code (e.g., 45885, 15113) |
| `course_name` | TEXT NOT NULL | Course name (e.g., Data Visualization) |
| `instructor` | TEXT | Instructor name |
| `days` | TEXT | Days course meets (M W, T Th, etc.) |
| `start_time` | TEXT | Class start time (e.g., 10:00) |
| `end_time` | TEXT | Class end time (e.g., 11:45) |
| `location` | TEXT | Building and room number (e.g., TEP 2112) |
| `mini` | TEXT | Mini semester (Mini 3 or Mini 4) |

**Sample Data:** 10 course rows total (5 from Mini 3, 5 from Mini 4; `15113` appears in both minis)

---

## How to Run

### Installation
No external dependencies required! Python 3 and SQLite3 are built-in.

### Setup
1. Clone or download this repository
2. Navigate to the project folder:
   ```bash
   cd course_planner
   ```
3. Initialize the database (only needed on first run):
   ```bash
   python3 database.py
   python3 insert_data.py
   ```

### Running the App
```bash
python3 app.py
```

The CLI menu will appear with 6 options. Follow the on-screen prompts.

---

## CRUD Operations

### **CREATE** — Add a New Course
- **Menu Option:** 3
- **How it works:** Enter course code, name, instructor, days, times, location, and mini semester
- **Example:** Adding a new course "45999: Advanced AI" meeting T Th 10:00-11:45 in TEP 2111

### **READ** — View All Courses
- **Menu Option:** 1
- **How it works:** Displays a formatted table of all 10 course rows with ID, code, name, instructor, times, location, and mini semester
- **Example output:**
  ```
  ID    Code     Course Name          Instructor          Time          Location
  1     45885    Data Visualization   Benjamin Collier    10:00-11:45   TEP 2112
  ...
  ```

### **READ (with Filter)** — Search Courses by Day
- **Menu Option:** 2
- **How it works:** Enter a day pattern (M W or T Th) to filter courses
- **Example:** Searching for "M W" returns 5 courses that meet on Monday/Wednesday
- **SQL Query:** `SELECT * FROM courses WHERE days LIKE ?`

### **UPDATE** — Update Course Location
- **Menu Option:** 4
- **How it works:** Enter a course ID and new location; the location is updated
- **Example:** Change course 1's location from TEP 2112 to DH A401
- **SQL Query:** `UPDATE courses SET location = ? WHERE id = ?`

### **DELETE** — Delete a Course
- **Menu Option:** 5
- **How it works:** Enter a course ID; the app confirms the course details before deletion
- **Example:** Delete course 5 after dropping it
- **SQL Query:** `DELETE FROM courses WHERE id = ?`

---

## File Structure

```
course_planner/
├── app.py              # Main CLI application with all functions
├── database.py         # Database initialization script
├── insert_data.py      # Sample data insertion script
├── schedule.db         # SQLite database (auto-generated, in .gitignore)
├── README.md           # This file
└── .gitignore          # Ignore database and cache files
```

---

## Key Features

✓ **Parameterized Queries:** All SQL uses `?` placeholders to prevent SQL injection  
✓ **User Confirmation:** Delete operation asks for confirmation before removing data  
✓ **Clear Formatting:** Course listings are displayed in easy-to-read tables  
✓ **Error Handling:** Invalid menu choices and missing records are handled gracefully  
✓ **Persistent Storage:** All changes are committed to the SQLite database

---

## Dependencies

- Python 3.6+
- SQLite3 (built-in with Python)

No pip packages required!

---

## Notes

- The database file (`schedule.db`) is generated on first run and is excluded from version control (see `.gitignore`)
- All sample data can be re-inserted by running `insert_data.py`
- Timestamps are stored as TEXT in YYYY-MM-DD format for consistency

---

## Author

Ruize (Ray) Ma  
CMU Tepper School of Business, MBA Candidate  
Spring 2026
