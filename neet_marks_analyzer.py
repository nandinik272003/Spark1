"""
NEET Marks Analyzer
A Python application to analyze NEET (National Eligibility cum Entrance Test) marks
"""

import json
import os
from typing import List, Dict, Tuple

class NEETMarksAnalyzer:
    def __init__(self, data_file: str = "neet_data.json"):
        self.data_file = data_file
        self.students = self.load_data()
    
    def load_data(self) -> List[Dict]:
        """Load student data from JSON file"""
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as f:
                return json.load(f)
        return []
    
    def save_data(self):
        """Save student data to JSON file"""
        with open(self.data_file, 'w') as f:
            json.dump(self.students, f, indent=2)
    
    def add_student(self, name: str, physics: int, chemistry: int, biology: int, total: int = None):
        """Add a new student with their NEET marks"""
        if total is None:
            total = physics + chemistry + biology
            
        student = {
            "name": name,
            "physics": physics,
            "chemistry": chemistry,
            "biology": biology,
            "total": total,
            "percentage": round((total / 720) * 100, 2),  # NEET max marks = 720
            "rank": None
        }
        
        # Check if student already exists
        for existing_student in self.students:
            if existing_student["name"].lower() == name.lower():
                print(f"Student {name} already exists!")
                return False
        
        self.students.append(student)
        self.update_ranks()
        self.save_data()
        return True
    
    def update_ranks(self):
        """Update ranks based on total marks"""
        # Sort students by total marks in descending order
        self.students.sort(key=lambda x: x["total"], reverse=True)
        
        # Assign ranks
        for i, student in enumerate(self.students):
            student["rank"] = i + 1
    
    def get_top_students(self, n: int = 10) -> List[Dict]:
        """Get top N students based on total marks"""
        return self.students[:n]
    
    def get_subject_toppers(self) -> Dict[str, Dict]:
        """Get toppers in each subject"""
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
    
    def get_statistics(self) -> Dict:
        """Calculate statistics for all subjects"""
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
                "max": max(physics_marks)
            },
            "chemistry": {
                "avg": round(sum(chemistry_marks) / len(chemistry_marks), 2),
                "min": min(chemistry_marks),
                "max": max(chemistry_marks)
            },
            "biology": {
                "avg": round(sum(biology_marks) / len(biology_marks), 2),
                "min": min(biology_marks),
                "max": max(biology_marks)
            },
            "total": {
                "avg": round(sum(total_marks) / len(total_marks), 2),
                "min": min(total_marks),
                "max": max(total_marks)
            },
            "total_students": len(self.students)
        }
    
    def search_student(self, name: str) -> Dict:
        """Search for a student by name"""
        for student in self.students:
            if student["name"].lower() == name.lower():
                return student
        return None
    
    def delete_student(self, name: str) -> bool:
        """Delete a student by name"""
        for i, student in enumerate(self.students):
            if student["name"].lower() == name.lower():
                del self.students[i]
                self.update_ranks()
                self.save_data()
                return True
        return False
    
    def display_results(self):
        """Display all results in a formatted way"""
        if not self.students:
            print("No student data found.")
            return
        
        print("\n" + "="*80)
        print("NEET MARKS ANALYZER REPORT")
        print("="*80)
        
        # Top 10 students
        print("\nTOP 10 STUDENTS:")
        print("-" * 80)
        print(f"{'Rank':<6} {'Name':<25} {'Physics':<10} {'Chemistry':<12} {'Biology':<10} {'Total':<8} {'Percentage':<12}")
        print("-" * 80)
        
        for student in self.get_top_students(10):
            print(f"{student['rank']:<6} {student['name']:<25} {student['physics']:<10} "
                  f"{student['chemistry']:<12} {student['biology']:<10} {student['total']:<8} "
                  f"{student['percentage']:<12}")
        
        # Subject toppers
        print("\n\nSUBJECT TOPPERS:")
        print("-" * 50)
        toppers = self.get_subject_toppers()
        for subject, student in toppers.items():
            print(f"{subject.title()} Topper: {student['name']} ({student[subject.lower()] if subject.lower() in student else student['total']} marks)")
        
        # Statistics
        print("\n\nSTATISTICS:")
        print("-" * 50)
        stats = self.get_statistics()
        print(f"Total Students: {stats['total_students']}")
        print(f"Overall Average: {stats['total']['avg']} marks")
        print(f"Highest Score: {stats['total']['max']} marks")
        print(f"Lowest Score: {stats['total']['min']} marks")
        print(f"Physics Average: {stats['physics']['avg']} marks")
        print(f"Chemistry Average: {stats['chemistry']['avg']} marks")
        print(f"Biology Average: {stats['biology']['avg']} marks")

def main():
    analyzer = NEETMarksAnalyzer()
    
    # Add sample data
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
    
    print("Adding sample student data...")
    for name, physics, chemistry, biology in sample_data:
        analyzer.add_student(name, physics, chemistry, biology)
    
    # Display results
    analyzer.display_results()
    
    # Interactive section
    print("\n" + "="*80)
    print("ADD YOUR OWN NEET STUDENT DATA")
    print("="*80)
    
    while True:
        try:
            name = input("\nEnter student name (or 'quit' to exit): ").strip()
            if name.lower() == 'quit':
                break
                
            physics = int(input("Enter Physics marks (0-200): "))
            chemistry = int(input("Enter Chemistry marks (0-200): "))
            biology = int(input("Enter Biology marks (0-200): "))
            
            # Validate marks
            if not (0 <= physics <= 200 and 0 <= chemistry <= 200 and 0 <= biology <= 200):
                print("Error: Marks should be between 0 and 200 for each subject!")
                continue
            
            if analyzer.add_student(name, physics, chemistry, biology):
                print(f"Successfully added student: {name}")
            else:
                print("Failed to add student!")
                
        except ValueError:
            print("Error: Please enter valid numeric marks!")
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"Error: {e}")
    
    # Display updated results
    print("\n" + "="*80)
    print("FINAL NEET ANALYSIS REPORT")
    print("="*80)
    analyzer.display_results()

if __name__ == "__main__":
    main()