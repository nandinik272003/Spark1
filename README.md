# Student Marks Analyzer

A Python program to analyze student marks, calculate statistics, and assign grades.

## Features

- Add students with their marks
- Calculate average marks for each student
- Assign letter grades based on marks (A, B, C, D, F)
- Display individual student results
- Show class statistics (class average, highest/lowest marks)
- Display grade distribution

## How to Run

1. Make sure you have Python installed on your system
2. Navigate to the directory containing the script
3. Run the program using:
   ```
   python student_marks_analyzer.py
   ```

## Usage

When you run the program:

1. It will first display analysis of sample data
2. Then you can add your own student data interactively:
   - Enter student names when prompted
   - Enter marks as comma-separated values (e.g., "85, 90, 78")
   - Type 'quit' when you're done adding students
3. The program will display updated results after you add new students

## Grade Calculation

- A: 90-100
- B: 80-89
- C: 70-79
- D: 60-69
- F: Below 60

## Sample Output

```
============================================================
STUDENT MARKS ANALYSIS REPORT
============================================================

Student Name         Marks           Average    Grade     

------------------------------------------------------------
Alice Johnson        85, 92, 78, 96, 88 87.80      B         
Bob Smith            75, 82, 68, 79, 74 75.60      C         
Charlie Brown        95, 98, 92, 94, 97 95.20      A         
Diana Prince         68, 72, 65, 71, 69 69.00      D         
Edward Davis         88, 85, 91, 87, 90 88.20      B         

------------------------------------------------------------
CLASS STATISTICS
------------------------------------------------------------
Class Average: 85.16
Highest Marks: Charlie Brown (95.20)
Lowest Marks: Diana Prince (69.00)

Grade Distribution:
  Grade A: 1 student(s)
  Grade B: 2 student(s)
  Grade C: 1 student(s)
  Grade D: 1 student(s)
  Grade F: 0 student(s)
```