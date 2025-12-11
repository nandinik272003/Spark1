from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__, template_folder='spark_templates')
app.secret_key = 'neet-spark-analyzer-secret-key'

# File to store student data
DATA_FILE = 'neet_spark_data.json'

class NEETSparkAnalyzer:
    def __init__(self, data_file):
        self.data_file = data_file
        self.students = self.load_data()
    
    def load_data(self):
        """Load student data from JSON file"""
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as f:
                return json.load(f)
        return []
    
    def save_data(self):
        """Save student data to JSON file"""
        with open(self.data_file, 'w') as f:
            json.dump(self.students, f, indent=2)
    
    def add_student(self, name, physics, chemistry, biology):
        """Add a new student with their NEET marks"""
        total = physics + chemistry + biology
        percentage = round((total / 720) * 100, 2)  # NEET max marks = 720
            
        student = {
            "name": name,
            "physics": physics,
            "chemistry": chemistry,
            "biology": biology,
            "total": total,
            "percentage": percentage,
            "rank": None,
            "timestamp": datetime.now().isoformat()
        }
        
        # Check if student already exists
        for existing_student in self.students:
            if existing_student["name"].lower() == name.lower():
                return False
        
        self.students.append(student)
        self.update_ranks()
        self.save_data()
        return True
    
    def update_ranks(self):
        """Update ranks based on total marks (similar to Spark sortBy)"""
        # Sort students by total marks in descending order
        self.students.sort(key=lambda x: x["total"], reverse=True)
        
        # Assign ranks
        for i, student in enumerate(self.students):
            student["rank"] = i + 1
    
    def get_top_students(self, n=10):
        """Get top N students (similar to Spark take)"""
        return self.students[:n]
    
    def filter_students_by_percentage(self, min_percentage):
        """Filter students by minimum percentage (similar to Spark filter)"""
        return [s for s in self.students if s["percentage"] >= min_percentage]
    
    def get_subject_toppers(self):
        """Get toppers in each subject (similar to Spark groupBy and max)"""
        if not self.students:
            return {}
        
        physics_topper = max(self.students, key=lambda x: x["physics"])
        chemistry_topper = max(self.students, key=lambda x: x["chemistry"])
        biology_topper = max(self.students, key=lambda x: x["biology"])
        total_topper = max(self.students, key=lambda x: x["total"])
        
        return {
            "physics": physics_topper,
            "chemistry": chemistry_topper,
            "biology": biology_topper,
            "total": total_topper
        }
    
    def get_statistics(self):
        """Calculate statistics (similar to Spark aggregate functions)"""
        if not self.students:
            return {}
        
        physics_marks = [s["physics"] for s in self.students]
        chemistry_marks = [s["chemistry"] for s in self.students]
        biology_marks = [s["biology"] for s in self.students]
        total_marks = [s["total"] for s in self.students]
        
        return {
            "physics": {
                "avg": round(sum(physics_marks) / len(physics_marks), 2),
                "min": min(physics_marks),
                "max": max(physics_marks),
                "count": len(physics_marks)
            },
            "chemistry": {
                "avg": round(sum(chemistry_marks) / len(chemistry_marks), 2),
                "min": min(chemistry_marks),
                "max": max(chemistry_marks),
                "count": len(chemistry_marks)
            },
            "biology": {
                "avg": round(sum(biology_marks) / len(biology_marks), 2),
                "min": min(biology_marks),
                "max": max(biology_marks),
                "count": len(biology_marks)
            },
            "total": {
                "avg": round(sum(total_marks) / len(total_marks), 2),
                "min": min(total_marks),
                "max": max(total_marks),
                "count": len(total_marks)
            },
            "total_students": len(self.students)
        }
    
    def search_student(self, name):
        """Search for a student by name"""
        for student in self.students:
            if student["name"].lower() == name.lower():
                return student
        return None
    
    def delete_student(self, name):
        """Delete a student by name"""
        for i, student in enumerate(self.students):
            if student["name"].lower() == name.lower():
                del self.students[i]
                self.update_ranks()
                self.save_data()
                return True
        return False
    
    def reset_data(self):
        """Reset all data"""
        self.students = []
        if os.path.exists(self.data_file):
            os.remove(self.data_file)
        return True

# Initialize analyzer
analyzer = NEETSparkAnalyzer(DATA_FILE)

@app.route('/')
def index():
    # Add sample data if no data exists
    if not analyzer.students:
        sample_data = [
            ("Aarav Patel", 180, 175, 178),
            ("Zara Khan", 170, 180, 172),
            ("Arjun Reddy", 175, 170, 180),
            ("Priya Sharma", 165, 175, 170),
            ("Rohan Gupta", 180, 165, 175),
            ("Meera Desai", 172, 178, 174),
            ("Kabir Singh", 168, 172, 176),
            ("Anaya Iyer", 178, 174, 170),
            ("Dev Malhotra", 174, 168, 178),
            ("Ishaan Nair", 176, 176, 172),
            ("Saanvi Rao", 171, 179, 173),
            ("Advik Menon", 177, 171, 175),
            ("Diya Pillai", 169, 173, 177),
            ("Vihaan Chatterjee", 173, 177, 169),
            ("Aanya Bose", 179, 169, 174)
        ]
        
        for name, physics, chemistry, biology in sample_data:
            analyzer.add_student(name, physics, chemistry, biology)
    
    top_students = analyzer.get_top_students(10)
    subject_toppers = analyzer.get_subject_toppers()
    stats = analyzer.get_statistics()
    
    return render_template('spark_index.html', 
                          students=top_students, 
                          toppers=subject_toppers, 
                          stats=stats)

@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        try:
            name = request.form['name'].strip()
            physics = int(request.form['physics'])
            chemistry = int(request.form['chemistry'])
            biology = int(request.form['biology'])
            
            # Validate marks
            if not (0 <= physics <= 200 and 0 <= chemistry <= 200 and 0 <= biology <= 200):
                flash('Error: Marks should be between 0 and 200 for each subject!', 'error')
                return redirect(url_for('add_student'))
            
            if not name:
                flash('Error: Please enter a student name!', 'error')
                return redirect(url_for('add_student'))
            
            if analyzer.add_student(name, physics, chemistry, biology):
                flash(f'Successfully added student: {name}', 'success')
                return redirect(url_for('index'))
            else:
                flash(f'Error: Student {name} already exists!', 'error')
                return redirect(url_for('add_student'))
                
        except ValueError:
            flash('Error: Please enter valid numeric marks!', 'error')
            return redirect(url_for('add_student'))
        except Exception as e:
            flash(f'Error: {str(e)}', 'error')
            return redirect(url_for('add_student'))
    
    return render_template('spark_add_student.html')

@app.route('/search', methods=['GET', 'POST'])
def search_student():
    student = None
    if request.method == 'POST':
        name = request.form['name'].strip()
        if name:
            student = analyzer.search_student(name)
            if not student:
                flash(f'No student found with name: {name}', 'error')
        else:
            flash('Please enter a student name to search', 'error')
    
    return render_template('spark_search_student.html', student=student)

@app.route('/analytics')
def analytics():
    stats = analyzer.get_statistics()
    top_students = analyzer.get_top_students(20)
    
    # Prepare data for charts
    percentages = [s['percentage'] for s in top_students]
    names = [s['name'] for s in top_students]
    
    return render_template('spark_analytics.html', 
                          stats=stats, 
                          percentages=percentages, 
                          names=names)

@app.route('/delete/<name>')
def delete_student(name):
    if analyzer.delete_student(name):
        flash(f'Successfully deleted student: {name}', 'success')
    else:
        flash(f'Error: Could not delete student: {name}', 'error')
    return redirect(url_for('index'))

@app.route('/reset')
def reset_data():
    analyzer.reset_data()
    flash('All data has been reset!', 'success')
    return redirect(url_for('index'))

@app.route('/api/stats')
def api_stats():
    stats = analyzer.get_statistics()
    return jsonify(stats)

if __name__ == '__main__':
    app.run(debug=True, port=5001)