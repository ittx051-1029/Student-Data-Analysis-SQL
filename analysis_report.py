import sqlite3

# Function to run queries and print results neatly
def run_query(title, query):
    conn = sqlite3.connect('university_data.db')
    cursor = conn.cursor()
    
    print(f"\n=== {title} ===")
    try:
        cursor.execute(query)
        results = cursor.fetchall()
        
        # Get column names
        column_names = [description[0] for description in cursor.description]
        print(f"{column_names}")
        print("-" * 50)
        
        # Print rows
        if results:
            for row in results:
                # Format row for cleaner output
                print(row)
        else:
            print("No results found.")
            
    except Exception as e:
        print(f"Error: {e}")
    finally:
        conn.close()

# --- SQL QUERIES START HERE ---

# 1. Top 5 Students by GPA
q1 = """
SELECT name, department, gpa 
FROM students 
ORDER BY gpa DESC 
LIMIT 5
"""
run_query("TOP 5 HIGH ACHIEVERS", q1)

# 2. Average GPA per Department
q2 = """
SELECT department, ROUND(AVG(gpa), 2) as avg_gpa 
FROM students 
GROUP BY department 
ORDER BY avg_gpa DESC
"""
run_query("AVERAGE GPA BY DEPARTMENT", q2)

# 3. Students with Low Attendance (< 70%)
q3 = """
SELECT name, department, attendance_percentage 
FROM students 
WHERE attendance_percentage < 70
"""
run_query("STUDENTS WITH SHORT ATTENDANCE (<70%)", q3)

# 4. Count of Students per Semester
q4 = """
SELECT semester, COUNT(*) as student_count
FROM students
GROUP BY semester
ORDER BY semester ASC
"""
run_query("STUDENT COUNT PER SEMESTER", q4)