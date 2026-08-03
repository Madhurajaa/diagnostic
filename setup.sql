-- Day 2 Diagnostic: Exercise B
-- Setup script for college.db
-- Run: sqlite3 college.db < setup.sql

CREATE TABLE IF NOT EXISTS students (
    id        INTEGER PRIMARY KEY,
    name      TEXT    NOT NULL,
    city      TEXT,
    join_date TEXT
);

CREATE TABLE IF NOT EXISTS courses (
    id    INTEGER PRIMARY KEY,
    title TEXT    NOT NULL,
    fee   INTEGER
);

CREATE TABLE IF NOT EXISTS enrollments (
    id         INTEGER PRIMARY KEY,
    student_id INTEGER,
    course_id  INTEGER,
    score      INTEGER,
    FOREIGN KEY (student_id) REFERENCES students(id),
    FOREIGN KEY (course_id)  REFERENCES courses(id)
);

INSERT INTO students VALUES
 (1, 'Anitha',  'Bengaluru', '2024-01-15'),
 (2, 'Bhavani', 'Mysuru',    '2024-02-10'),
 (3, 'Chitra',  'Bengaluru', '2024-01-22'),
 (4, 'Deepa',   'Hubballi',  '2024-03-05'),
 (5, 'Esther',  'Bengaluru', '2024-02-28'),
 (6, 'Farida',  'Mangaluru', '2024-04-12'),
 (7, 'Geetha',  'Bengaluru', '2024-03-30'),
 (8, 'Hema',    'Mysuru',    '2024-05-01');

INSERT INTO courses VALUES
 (1, 'Python Programming', 6500),
 (2, 'Web Development',    4800),
 (3, 'Database Systems',   5200),
 (4, 'Data Structures',    7000);

INSERT INTO enrollments VALUES
 (1,  1, 1, 88),
 (2,  1, 3, 76),
 (3,  2, 2, 54),
 (4,  3, 1, 92),
 (5,  3, 4, 85),
 (6,  4, 2, 67),
 (7,  5, 1, 95),
 (8,  5, 3, 89),
 (9,  5, 4, 91),
 (10, 6, 2, 43),
 (11, 7, 4, 78),
 (12, 7, 1, 81);
