import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for

# Import your processing functions
from utils.processing import (
    DB_PATH,
    init_db,
    load_to_db,
    read_students,
    read_courses,
    get_section_report,
    get_student_report
)

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "data"

os.makedirs("data", exist_ok=True)
os.makedirs("db", exist_ok=True)

# Initialize DB if it doesn't exist
if not os.path.exists("db/corporate.db"):
    init_db()



# HOME PAGE

@app.route("/")
def index():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT cohort_name FROM Cohort")
    cohorts = [row[0] for row in cur.fetchall()]
    conn.close()
    return render_template("index.html", cohorts=cohorts)



# HELPER: Get all cohort names

def get_all_cohorts():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT cohort_name FROM Cohort ORDER BY cohort_id")
    cohorts = [row[0] for row in cur.fetchall()]
    conn.close()
    return cohorts



# ENROLL STUDENTS

@app.route("/enroll_students", methods=["GET", "POST"])
def enroll_students():
    cohorts = get_all_cohorts()
    message = ""

    if request.method == "POST":
        cohort = request.form.get("cohort")
        student_file = request.files.get("student_file")

        if not cohort:
            return "Please select a cohort.", 400

        if student_file:
            student_path = os.path.join(app.config["UPLOAD_FOLDER"], f"{cohort}_students.csv")
            student_file.save(student_path)

            students = read_students(student_path)
            load_to_db(students, [], cohort_name=cohort)
            message = f"✅ Successfully enrolled {len(students)} students to {cohort}."
    
    return render_template("enroll_students.html", cohorts=cohorts, message=message)



# ADD COURSE (FIXED)

@app.route("/add-course", methods=["GET", "POST"])
def add_course():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT cohort_name FROM Cohort")
    cohorts = [row[0] for row in cur.fetchall()]
    conn.close()

    message = ""
    if request.method == "POST":
        cohort_name = request.form.get("cohort")
        course_file = request.files.get("course_file")

        if cohort_name and course_file:
            # Save course file
            course_path = os.path.join(app.config["UPLOAD_FOLDER"], f"{cohort_name}_courses.txt")
            course_file.save(course_path)

            # Read and store courses into DB
            courses = read_courses(course_path)
            load_to_db([], courses, cohort_name=cohort_name)

            message = "Courses successfully uploaded."

    return render_template("add_course.html", cohorts=cohorts, message=message)


# SECTION REPORT

@app.route("/report_sections")
def report_sections():
    cohort = request.args.get("cohort")
    report = get_section_report(cohort_name=cohort)
    cohorts = get_all_cohorts()
    return render_template("report_sections.html", report=report, cohorts=cohorts)


# STUDENT REPORT
@app.route("/report_students")
def report_students():
    cohort = request.args.get("cohort")
    report = get_student_report(cohort_name=cohort)
    cohorts = get_all_cohorts()
    return render_template("report_students.html", report=report, cohorts=cohorts)



# MANAGE COHORTS

@app.route("/manage_cohorts", methods=["GET", "POST"])
def manage_cohorts():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    if request.method == "POST":
        cohort_name = request.form.get("cohort_name").strip()
        if cohort_name:
            cur.execute("INSERT OR IGNORE INTO Cohort (cohort_name) VALUES (?)", (cohort_name,))
            conn.commit()

    cur.execute("SELECT cohort_id, cohort_name FROM Cohort ORDER BY cohort_id")
    cohorts = cur.fetchall()
    conn.close()

    return render_template("manage_cohorts.html", cohorts=cohorts)


# MAIN

if __name__ == "__main__":
    app.run(debug=True)
