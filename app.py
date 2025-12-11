from flask import Flask, render_template, request, redirect, url_for, flash
import json
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

# File to store student data
DATA_FILE = 'students.json'

# Grade calculation function
def calculate_grade(average):
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    else:
        return 'F'

# Calculate average
def calculate_average(marks):
    if not marks:
        return 0
    return sum(marks) / len(marks)

# Load students from file
def load_students():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return []

# Save students to file
def save_students(students):
    with open(DATA_FILE, 'w') as f:
        json.dump(students, f)

# Get class statistics
def get_class_stats(students):
    if not students:
        return {
            'class_average': 0,
            'highest_student': None,
            'lowest_student': None,
            'grade_distribution': {'A': 0, 'B': 0, 'C': 0, 'D': 0, 'F': 0}
        }
    
    # Calculate averages for all students
    for student in students:
        student['average'] = calculate_average(student['marks'])
        student['grade'] = calculate_grade(student['average'])
    
    # Class average
    total_avg = sum(student['average'] for student in students)
    class_average = total_avg / len(students)
    
    # Highest and lowest
    sorted_students = sorted(students, key=lambda x: x['average'], reverse=True)
    highest_student = sorted_students[0]
    lowest_student = sorted_students[-1]
    
    # Grade distribution
    grade_distribution = {'A': 0, 'B': 0, 'C': 0, 'D': 0, 'F': 0}
    for student in students:
        grade_distribution[student['grade']] += 1
    
    return {
        'class_average': class_average,
        'highest_student': highest_student,
        'lowest_student': lowest_student,
        'grade_distribution': grade_distribution
    }

# Helper function for template width percentage
def width_percentage(count, total):
    if total == 0:
        return 0
    return int((count / total) * 100)

@app.route('/')
def index():
    students = load_students()
    stats = get_class_stats(students)
    return render_template('index.html', students=students, stats=stats, width_percentage=width_percentage)

@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        name = request.form['name'].strip()
        marks_str = request.form['marks'].strip()
        
        if not name:
            flash('Please enter a student name', 'error')
            return redirect(url_for('add_student'))
        
        if not marks_str:
            flash('Please enter marks', 'error')
            return redirect(url_for('add_student'))
        
        try:
            # Parse marks
            marks = [int(mark.strip()) for mark in marks_str.split(',') if mark.strip()]
            if not marks:
                flash('Please enter valid marks', 'error')
                return redirect(url_for('add_student'))
        except ValueError:
            flash('Please enter valid numeric marks separated by commas', 'error')
            return redirect(url_for('add_student'))
        
        # Load existing students
        students = load_students()
        
        # Check if student already exists
        for student in students:
            if student['name'].lower() == name.lower():
                flash(f'Student "{name}" already exists', 'error')
                return redirect(url_for('add_student'))
        
        # Add new student
        new_student = {
            'name': name,
            'marks': marks
        }
        students.append(new_student)
        save_students(students)
        
        flash(f'Student "{name}" added successfully!', 'success')
        return redirect(url_for('index'))
    
    return render_template('add_student.html')

@app.route('/delete/<name>')
def delete_student(name):
    students = load_students()
    students = [student for student in students if student['name'] != name]
    save_students(students)
    flash(f'Student "{name}" deleted successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/reset')
def reset_data():
    if os.path.exists(DATA_FILE):
        os.remove(DATA_FILE)
    flash('All data has been reset!', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)