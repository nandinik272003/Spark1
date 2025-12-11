# NEET Marks Analyzer

A Python application to analyze NEET (National Eligibility cum Entrance Test) marks for medical aspirants.

## Features

- Add student records with Physics, Chemistry, and Biology marks
- Calculate total marks and percentages
- Rank students based on their performance
- Identify subject toppers
- Generate comprehensive statistics
- Persistent data storage using JSON

## How to Run

1. Make sure you have Python installed on your system
2. Navigate to the directory containing the script
3. Run the program using:
   ```
   python neet_marks_analyzer.py
   ```

## NEET Exam Information

- **Maximum Marks**: 720 (200 each for Physics, Chemistry, and Biology)
- **Duration**: 3 hours
- **Marking Scheme**: 
  - Correct answer: +4 marks
  - Incorrect answer: -1 mark
  - Unattempted: 0 marks

## Usage

When you run the program:

1. It will first display analysis of sample data
2. Then you can add your own student data interactively:
   - Enter student names
   - Enter marks for Physics, Chemistry, and Biology (0-200 each)
   - Type 'quit' when you're done adding students
3. The program will display updated results after you add new students

## Sample Output

```
================================================================================
NEET MARKS ANALYZER REPORT
================================================================================

TOP 10 STUDENTS:
--------------------------------------------------------------------------------
Rank   Name                      Physics    Chemistry    Biology    Total    Percentage  
--------------------------------------------------------------------------------
1      Aarav Patel               180        175          178        533      74.03       
2      Arjun Reddy               175        170          180        525      72.92       
3      Meera Desai               172        178          174        524      72.78       
4      Zara Khan                 170        180          172        522      72.5        
5      Rohan Gupta               180        165          175        520      72.22       
6      Saanvi Rao                171        179          173        523      72.64       
7      Ishaan Nair               176        176          172        524      72.78       
8      Anaya Iyer                178        174          170        522      72.5        
9      Vihaan Chatterjee         173        177          169        519      72.08       
10     Dev Malhotra              174        168          178        520      72.22       


SUBJECT TOPPERS:
--------------------------------------------------
Physics Topper: Aarav Patel (180 marks)
Chemistry Topper: Zara Khan (180 marks)
Biology Topper: Arjun Reddy (180 marks)
Total Topper: Aarav Patel (533 marks)


STATISTICS:
--------------------------------------------------
Total Students: 15
Overall Average: 518.47 marks
Highest Score: 533 marks
Lowest Score: 492 marks
Physics Average: 174.2 marks
Chemistry Average: 173.4 marks
Biology Average: 173.6 marks
```