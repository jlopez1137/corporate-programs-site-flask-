DROP TABLE IF EXISTS Enrollment;
DROP TABLE IF EXISTS Section;
DROP TABLE IF EXISTS Course;
DROP TABLE IF EXISTS Student;
DROP TABLE IF EXISTS Cohort;

CREATE TABLE Cohort (
    cohort_id INTEGER PRIMARY KEY AUTOINCREMENT,
    cohort_name TEXT UNIQUE
);

CREATE TABLE Student (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id TEXT UNIQUE,
    first_name TEXT,
    last_name TEXT,
    email TEXT
);

CREATE TABLE Course (
    course_id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_name TEXT
);

CREATE TABLE Section (
    section_id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_id INTEGER,
    cohort_id INTEGER,
    section_number INTEGER,
    section_name TEXT,
    FOREIGN KEY(course_id) REFERENCES Course(course_id),
    FOREIGN KEY(cohort_id) REFERENCES Cohort(cohort_id)
);


CREATE TABLE Enrollment (
    enrollment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    section_id INTEGER,
    FOREIGN KEY(student_id) REFERENCES Student(student_id),
    FOREIGN KEY(section_id) REFERENCES Section(section_id)
);
