"""
Step 4: View All Courses Function
Display all courses from the database
"""

import sqlite3

def find_course_by_id_or_code(cur, identifier):
    """
    Find one course using either:
    - database row id (e.g., 1, 2, 3...)
    - course code (e.g., 45807, 15113)
    """
    # Try matching by row ID first
    cur.execute("SELECT * FROM courses WHERE id = ?", (identifier,))
    course = cur.fetchone()
    if course:
        return course

    # If not found, try matching by course_code
    cur.execute("SELECT * FROM courses WHERE course_code = ?", (identifier,))
    course = cur.fetchone()
    return course

def view_all_courses():
    """
    Retrieves and displays all courses from the database.
    Uses SELECT * to fetch all rows.
    Uses fetchall() to get all results at once.
    """
    # Connect to the database
    conn = sqlite3.connect('schedule.db')
    cur = conn.cursor()
    
    # Execute SELECT * to retrieve all rows from the courses table
    cur.execute("SELECT * FROM courses")
    
    # fetchall() returns a list of all rows
    # Each row is a tuple containing all column values
    rows = cur.fetchall()
    
    # Print header for clarity
    print("\n" + "="*120)
    print(f"{'ID':<5} {'Code':<8} {'Course Name':<25} {'Instructor':<20} {'Days':<8} {'Time':<15} {'Location':<12} {'Mini':<8}")
    print("="*120)
    
    # Iterate through each row and print in a formatted way
    for row in rows:
        # row is a tuple: (id, course_code, course_name, instructor, days, start_time, end_time, location, mini)
        id_val = row[0]
        course_code = row[1]
        course_name = row[2]
        instructor = row[3]
        days = row[4]
        time_str = f"{row[5]}-{row[6]}"  # Combine start and end time
        location = row[7]
        mini = row[8]
        
        print(f"{id_val:<5} {course_code:<8} {course_name:<25} {instructor:<20} {days:<8} {time_str:<15} {location:<12} {mini:<8}")
    
    print("="*120)
    print(f"Total courses: {len(rows)}\n")
    
    conn.close()

def search_courses_by_day():
    """
    Filter courses by day pattern (e.g., 'M W' or 'T Th').
    Uses WHERE clause with LIKE operator to find matching days.
    """
    # Connect to the database
    conn = sqlite3.connect('schedule.db')
    cur = conn.cursor()
    
    # Ask user for day pattern
    day_pattern = input("\nEnter day pattern to search (M W, T Th, etc.): ").strip()
    
    # Execute SELECT with WHERE clause
    # LIKE with %...% supports partial matches:
    # - input "M W" finds exactly M W rows
    # - input "W" also finds M W rows
    # The ? placeholder prevents SQL injection
    cur.execute("SELECT * FROM courses WHERE days LIKE ?", (f"%{day_pattern}%",))
    
    # fetchall() returns all matching rows
    rows = cur.fetchall()
    
    # Print results
    if rows:
        print("\n" + "="*120)
        print(f"Courses on {day_pattern}:")
        print("="*120)
        print(f"{'ID':<5} {'Code':<8} {'Course Name':<25} {'Instructor':<20} {'Time':<15} {'Location':<12} {'Mini':<8}")
        print("="*120)
        
        for row in rows:
            id_val = row[0]
            course_code = row[1]
            course_name = row[2]
            instructor = row[3]
            time_str = f"{row[5]}-{row[6]}"
            location = row[7]
            mini = row[8]
            
            print(f"{id_val:<5} {course_code:<8} {course_name:<25} {instructor:<20} {time_str:<15} {location:<12} {mini:<8}")
        
        print("="*120)
        print(f"Found {len(rows)} course(s)\n")
    else:
        print(f"\n✗ No courses found on {day_pattern}\n")
    
    conn.close()

def add_course():
    """
    Add a new course to the database.
    Collects all course information from user input.
    Uses parameterized query to prevent SQL injection.
    """
    # Connect to the database
    conn = sqlite3.connect('schedule.db')
    cur = conn.cursor()
    
    print("\n--- Add a New Course ---")
    
    # Collect course information from user input
    course_code = input("Enter course code (e.g., 45885): ").strip()
    course_name = input("Enter course name (e.g., Data Visualization): ").strip()
    instructor = input("Enter instructor name: ").strip()
    days = input("Enter days (M W or T Th): ").strip()
    start_time = input("Enter start time (e.g., 10:00): ").strip()
    end_time = input("Enter end time (e.g., 11:45): ").strip()
    location = input("Enter location (e.g., TEP 2112): ").strip()
    mini = input("Enter mini (Mini 3 or Mini 4): ").strip()
    
    # Execute INSERT with parameterized query
    # Each ? is a placeholder for a value (prevents SQL injection)
    # Values are provided as a tuple in the second argument
    cur.execute('''
        INSERT INTO courses (course_code, course_name, instructor, days, start_time, end_time, location, mini)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (course_code, course_name, instructor, days, start_time, end_time, location, mini))
    
    # Commit the changes to save them to disk
    conn.commit()
    
    print(f"\n✓ Course '{course_name}' added successfully!\n")
    
    conn.close()

def update_course_location():
    """
    Update the location of a course by its ID.
    Uses UPDATE...SET...WHERE to modify a specific row.
    Uses parameterized query to prevent SQL injection.
    """
    # Connect to the database
    conn = sqlite3.connect('schedule.db')
    cur = conn.cursor()
    
    print("\n--- Update Course Location ---")
    
    # Ask user for row ID or course code
    course_id = input("Enter row ID or course code to update (e.g., 5 or 45807): ").strip()
    new_location = input("Enter new location: ").strip()

    # Find the course first (supports both row ID and course code)
    course = find_course_by_id_or_code(cur, course_id)

    if not course:
        print(f"\n✗ No course found with row ID or code: {course_id}\n")
        conn.close()
        return

    actual_id = course[0]
    
    # Execute UPDATE statement
    # SET location = ? updates the location column
    # WHERE id = ? ensures only the specific course is updated
    # Values are provided as a tuple: (new_location, course_id)
    cur.execute(
        "UPDATE courses SET location = ? WHERE id = ?",
        (new_location, actual_id)
    )
    
    # Commit the changes to save them to disk
    conn.commit()
    
    # Check if any rows were updated
    if cur.rowcount > 0:
        print(f"\n✓ Course location updated successfully!")
        print(f"  Updated: {course[2]} (code {course[1]}, row ID {actual_id})\n")
    else:
        print(f"\n✗ No course found with row ID or code: {course_id}\n")
    
    conn.close()

def delete_course():
    """
    Delete a course from the database by its ID.
    Uses DELETE...WHERE to remove a specific row.
    Uses parameterized query to prevent SQL injection.
    """
    # Connect to the database
    conn = sqlite3.connect('schedule.db')
    cur = conn.cursor()
    
    print("\n--- Delete a Course ---")
    
    # Ask user for row ID or course code
    course_id = input("Enter row ID or course code to delete (e.g., 10 or 45678): ").strip()
    
    # First, show the course to confirm deletion
    # Supports both row ID and course code
    course = find_course_by_id_or_code(cur, course_id)
    
    if course:
        # Display the course information
        print(f"\nCourse to delete:")
        print(f"  ID: {course[0]}")
        print(f"  Code: {course[1]}")
        print(f"  Name: {course[2]}")
        print(f"  Instructor: {course[3]}")
        
        # Ask for confirmation
        confirm = input("\nAre you sure? (yes/no): ").strip().lower()
        
        if confirm == "yes":
            # Execute DELETE statement
            # WHERE id = ? ensures only the specific course is deleted
            cur.execute("DELETE FROM courses WHERE id = ?", (course[0],))
            
            # Commit the changes to save them to disk
            conn.commit()
            
            print(f"\n✓ Course deleted successfully!\n")
        else:
            print(f"\n✗ Deletion cancelled.\n")
    else:
        print(f"\n✗ No course found with row ID or code: {course_id}\n")
    
    conn.close()

def main():
    """
    Main CLI menu loop for the CMU Course Planner.
    Uses while True to create an infinite loop that exits on user choice.
    """
    while True:
        # Display the menu
        print("\n" + "="*50)
        print("    CMU COURSE PLANNER (Mini 3 & Mini 4)")
        print("="*50)
        print("1. View all courses")
        print("2. Search courses by day")
        print("3. Add a course")
        print("4. Update course location")
        print("5. Delete a course")
        print("6. Exit")
        print("="*50)
        
        # Get user choice
        choice = input("Enter your choice (1-6): ").strip()
        
        # Execute the corresponding function based on user choice
        if choice == "1":
            view_all_courses()
        elif choice == "2":
            search_courses_by_day()
        elif choice == "3":
            add_course()
        elif choice == "4":
            update_course_location()
        elif choice == "5":
            delete_course()
        elif choice == "6":
            print("\nGoodbye! Have a great semester!\n")
            break  # Exit the while loop
        else:
            print("\n✗ Invalid choice. Please enter 1-6.\n")

# Entry point for the program
if __name__ == "__main__":
    main()
