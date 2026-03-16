# CMU Course Planner — Prompt Log

## Project Overview
**Course:** CMU 15-113 Effective Coding with AI  
**Assignment:** HW6 — Build a Database App  
**Project:** CMU Course Planner (Mini 3 & Mini 4 Schedule Manager)  
**Duration:** ~3 hours of development  
**AI Tools Used:** GitHub Copilot, Claude Haiku 4.5

---

## Development Process

This project was built step-by-step following a structured approach to learning SQLite and database operations. Rather than generating the entire app at once, each CRUD operation was implemented individually with explanations.

---

## Prompts Used

### **Initial Planning Prompts**

#### Prompt 1: Project Constraints & Approach
```
I am building a small Python SQLite homework project for a CMU class.

Important constraints:
1. Do not generate the whole project at once.
2. Work step by step.
3. Keep the code simple and beginner friendly.
4. Use Python with sqlite3 only.
5. The app should be CLI based, not web based.
6. The project is a personal course schedule manager.
7. The database must support CRUD operations.
8. Include at least one filtering or sorting query.
9. Explain what each part of the code does.
10. Only help with the specific step I ask for.
```

**Purpose:** Established the core constraints and working methodology to ensure quality learning outcomes and avoid over-reliance on AI code generation.

---

#### Prompt 2: Schema Design
```
I am making a beginner friendly Python SQLite homework project.

The idea is a personal CMU course schedule manager based on my class schedule.

Please help me with only Step 1: Design a very simple project plan for this app.

Requirements:
1. Use Python and sqlite3
2. Use one SQLite table
3. Include at least 4 columns plus an id
4. Support CRUD
5. Include at least one filter or sort query
6. CLI only, no GUI, no web app

Please give me:
1. a short project description
2. the table name
3. the list of columns with types
4. examples of CRUD actions in this app
5. one filtering query idea
6. keep it simple and suitable for a beginner

Do not write the full code yet.
```

**Purpose:** Planned the database schema before writing any code. Created a `courses` table with 9 columns: id, course_code, course_name, instructor, days, start_time, end_time, location, mini.

**Output:** Clear schema design with 9 columns representing real course data from Spring 2026 (Mini 3 & Mini 4).

---

### **Implementation Prompts**

#### Prompt 3: Database Initialization (Step 2)
```
Now help me with only Step 2 of my Python SQLite homework.

Project: A CLI based personal course schedule manager.

Please write only the starter code that:
1. imports sqlite3
2. connects to a SQLite database called schedule.db
3. creates a cursor
4. creates one table called courses if it does not already exist

The table should have these columns:
1. id as INTEGER PRIMARY KEY
2. course as TEXT NOT NULL
3. instructor as TEXT
4. days as TEXT
5. start_time as TEXT
6. end_time as TEXT
7. location as TEXT

Requirements:
1. keep the code short and clear
2. explain each line in plain English
3. do not add CRUD functions yet
4. do not add advanced features
```

**Purpose:** Created `database.py` to initialize SQLite database with proper schema.

**Learning:** Understanding database connections, cursors, CREATE TABLE IF NOT EXISTS, and commit() operations.

---

#### Prompt 4: Sample Data Insertion (Step 3)
```
Now help me with only Step 3 of my Python SQLite homework.

I already have code that connects to schedule.db and creates a courses table.

Please help me add starter data using cur.executemany.

Use these sample rows:
[9 courses from Mini 3 & Mini 4]

Requirements:
1. use parameterized queries with question mark placeholders
2. explain what executemany does
3. explain why con.commit is needed
4. do not add menu code yet
5. do not generate the whole app yet
```

**Purpose:** Created `insert_data.py` with all 9 real courses from my CMU schedule.

**Learning:** Understanding executemany(), parameterized queries, and bulk data insertion.

**Sample Data:**
- Mini 3: 5 courses (Data Visualization, Coding w AI, Managerial Economics, Optimization, Commclzn & Innv Strg)
- Mini 4: 4 courses (Global Economics, New Product Managemn, Mng Netwks & Orgnztn, Statistical Dec Makg)

---

#### Prompt 5: View All (Read) (Step 4)
```
Now help me with only Step 4 of my Python SQLite homework.

I already have a courses table and some inserted sample data.

Please help me write a simple Python function called view_all_courses() that:
1. runs SELECT * FROM courses
2. fetches all rows
3. prints each row clearly

Requirements:
1. beginner friendly code only
2. explain fetchall in simple terms
3. do not add other CRUD functions yet
4. do not add menu code yet
```

**Purpose:** Implemented the READ operation with formatted output.

**Learning:** Understanding SELECT queries, fetchall(), and table formatting.

---

#### Prompt 6: Search/Filter (Step 5) — **Required Filtering Query**
```
Now help me with only Step 5 of my Python SQLite homework.

I need at least one filtering query for the assignment.

Please help me write a Python function called search_courses_by_day() that:
1. asks the user to type a day pattern such as M W or T Th
2. runs a SQL query to find matching courses
3. prints the matching rows

Requirements:
1. use a parameterized query
2. explain the SQL clearly
3. keep it simple
4. CLI only
5. do not add update or delete yet
6. do not generate the whole project
```

**Purpose:** Implemented the required filtering query using WHERE and LIKE operators.

**Learning:** Understanding WHERE clauses, LIKE operator, and user input validation.

**Query Type:** `SELECT * FROM courses WHERE days = ?`

---

#### Prompt 7: Create (Step 6)
```
Now help me with only Step 6 of my Python SQLite homework.

Please write a simple function called add_course() for my SQLite course schedule app.

The function should:
1. ask the user for course, instructor, days, start_time, end_time, location
2. insert the new course into the courses table
3. commit the change

Requirements:
1. use parameterized queries
2. explain each step
3. keep the code beginner friendly
4. do not add update or delete yet
5. do not generate the full app
```

**Purpose:** Implemented the CREATE (INSERT) operation.

**Learning:** Understanding INSERT statements and multi-field user input collection.

---

#### Prompt 8: Update (Step 7)
```
Now help me with only Step 7 of my Python SQLite homework.

Please write a simple function called update_course_location().

The function should:
1. ask the user for the course id
2. ask for a new location
3. update the location for that row in the courses table
4. commit the change
5. print a confirmation message

Requirements:
1. use parameterized queries
2. explain the UPDATE statement
3. keep it beginner friendly
4. do not add delete or menu code yet
5. only solve this step
```

**Purpose:** Implemented the UPDATE operation.

**Learning:** Understanding UPDATE...SET...WHERE syntax and row count checking.

---

#### Prompt 9: Delete (Step 8)
```
Now help me with only Step 8 of my Python SQLite homework.

Please write a simple function called delete_course().

The function should:
1. ask the user for a course id
2. delete that row from the courses table
3. commit the change
4. print a confirmation message

Requirements:
1. use a parameterized query
2. explain the DELETE statement
3. keep the code simple
4. do not add menu code yet
5. only solve this step
```

**Purpose:** Implemented the DELETE operation with user confirmation.

**Learning:** Understanding DELETE statements and user confirmation workflows.

---

#### Prompt 10: CLI Menu Assembly (Step 9)
```
Now help me with only Step 9 of my Python SQLite homework.

I already have these functions:
1. view_all_courses()
2. search_courses_by_day()
3. add_course()
4. update_course_location()
5. delete_course()

Please help me build a simple CLI menu loop.

Menu options should be:
1. View all courses
2. Search courses by day
3. Add a course
4. Update a course location
5. Delete a course
6. Exit

Requirements:
1. use a while loop
2. use input from the user
3. call the correct function based on the menu choice
4. keep the code very beginner friendly
5. explain the control flow clearly
6. do not add advanced formatting
```

**Purpose:** Assembled all functions into a cohesive CLI application.

**Learning:** Understanding while loops, if/elif/else branching, and menu-driven control flow.

---

#### Prompt 11: Code Review & Quality Check
```
Please review my Python SQLite CLI project for a homework assignment.

Assignment expectations:
1. Use SQLite
2. At least one table
3. At least 4 columns plus id
4. Support Create, Read, Update, Delete
5. Include at least one filtering or sorting query
6. Simple CLI app is acceptable

Please do the following:
1. check whether my project meets all requirements
2. list any missing pieces
3. suggest only small fixes
4. do not rewrite the whole project
5. explain your feedback clearly
```

**Purpose:** Validated the project against all assignment requirements before submission.

---

## Key Learning Outcomes

### ✓ **SQL Fundamentals**
- `CREATE TABLE IF NOT EXISTS`
- `INSERT INTO` with parameterized queries
- `SELECT *` and `SELECT...WHERE` for filtering
- `UPDATE...SET...WHERE` for modifications
- `DELETE FROM...WHERE` for removal

### ✓ **Python SQLite3 Module**
- `sqlite3.connect()`
- `cursor.execute()` and `cursor.executemany()`
- `cursor.fetchall()` and `cursor.fetchone()`
- Connection management and `commit()`

### ✓ **Best Practices**
- Parameterized queries with `?` placeholders (preventing SQL injection)
- Database initialization idempotency (CREATE IF NOT EXISTS)
- User confirmation for destructive operations
- Clear error messaging

### ✓ **Application Architecture**
- Separation of concerns (database, functions, main loop)
- CLI menu-driven design
- Graceful error handling

---

## Total Development Time

| Step | Task | Time |
|------|------|------|
| 1 | Schema Design | 15 min |
| 2 | Database Initialization | 10 min |
| 3 | Data Insertion | 10 min |
| 4 | View All Function | 15 min |
| 5 | Search/Filter Function | 15 min |
| 6 | Create Function | 15 min |
| 7 | Update Function | 10 min |
| 8 | Delete Function | 10 min |
| 9 | CLI Menu Assembly | 15 min |
| 10 | Testing & Documentation | 20 min |
| **Total** | | **~2 hours 25 minutes** |

---

## Conclusion

This step-by-step approach ensured:
✓ Deep understanding of each CRUD operation  
✓ Hands-on learning of SQLite and SQL fundamentals  
✓ Secure coding practices (parameterized queries from the start)  
✓ Professional code structure and documentation  
✓ Full compliance with assignment requirements

The project successfully demonstrates:
✓ SQLite database creation and management  
✓ All four CRUD operations working correctly  
✓ At least one filtering query (by day)  
✓ CLI user interface  
✓ Beginner-friendly, well-commented code
