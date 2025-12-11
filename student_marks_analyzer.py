class StudentMarksAnalyzer:
    def __init__(self):
        self.students = []
        
    def add_student(self, name, marks):
        """Add a student with their marks"""
        student = {
            'name': name,
            'marks': marks,
            'average': self.calculate_average(marks),
            'grade': self.calculate_grade(marks)
        }
        self.students.append(student)
    
    def calculate_average(self, marks):
        """Calculate average marks"""
        if not marks:
            return 0
        return sum(marks) / len(marks)
    
    def calculate_grade(self, marks):
        """Calculate grade based on average marks"""
        average = self.calculate_average(marks)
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
    
    def get_highest_marks(self):
        """Find student with highest average"""
        if not self.students:
            return None
        return max(self.students, key=lambda x: x['average'])
    
    def get_lowest_marks(self):
        """Find student with lowest average"""
        if not self.students:
            return None
        return min(self.students, key=lambda x: x['average'])
    
    def get_class_average(self):
        """Calculate class average"""
        if not self.students:
            return 0
        total_avg = sum(student['average'] for student in self.students)
        return total_avg / len(self.students)
    
    def display_results(self):
        """Display all results in a formatted way"""
        if not self.students:
            print("No students found.")
            return
        
        print("\n" + "="*60)
        print("STUDENT MARKS ANALYSIS REPORT")
        print("="*60)
        
        # Display individual student details
        print("\n{:<20} {:<15} {:<10} {:<10}".format("Student Name", "Marks", "Average", "Grade"))
        print("-"*60)
        
        for student in self.students:
            marks_str = ', '.join(map(str, student['marks']))
            print("{:<20} {:<15} {:<10.2f} {:<10}".format(
                student['name'], marks_str, student['average'], student['grade']
            ))
        
        # Display statistics
        print("\n" + "-"*60)
        print("CLASS STATISTICS")
        print("-"*60)
        print(f"Class Average: {self.get_class_average():.2f}")
        
        highest = self.get_highest_marks()
        if highest:
            print(f"Highest Marks: {highest['name']} ({highest['average']:.2f})")
        
        lowest = self.get_lowest_marks()
        if lowest:
            print(f"Lowest Marks: {lowest['name']} ({lowest['average']:.2f})")
        
        # Grade distribution
        print("\nGrade Distribution:")
        grade_counts = {'A': 0, 'B': 0, 'C': 0, 'D': 0, 'F': 0}
        for student in self.students:
            grade_counts[student['grade']] += 1
        
        for grade, count in grade_counts.items():
            print(f"  Grade {grade}: {count} student(s)")

def main():
    analyzer = StudentMarksAnalyzer()
    
    # Sample data - in a real application, this could come from user input or a file
    sample_data = [
        ("Alice Johnson", [85, 92, 78, 96, 88]),
        ("Bob Smith", [75, 82, 68, 79, 74]),
        ("Charlie Brown", [95, 98, 92, 94, 97]),
        ("Diana Prince", [68, 72, 65, 71, 69]),
        ("Edward Davis", [88, 85, 91, 87, 90])
    ]
    
    # Add sample students
    for name, marks in sample_data:
        analyzer.add_student(name, marks)
    
    # Display results
    analyzer.display_results()
    
    # Interactive section
    print("\n" + "="*60)
    print("ADD YOUR OWN STUDENT DATA")
    print("="*60)
    
    while True:
        name = input("\nEnter student name (or 'quit' to exit): ").strip()
        if name.lower() == 'quit':
            break
            
        try:
            marks_input = input("Enter marks separated by commas (e.g., 85, 90, 78): ").strip()
            marks = [int(mark.strip()) for mark in marks_input.split(',')]
            
            analyzer.add_student(name, marks)
            print(f"Added student: {name} with marks {marks}")
            
        except ValueError:
            print("Invalid input. Please enter marks as numbers separated by commas.")
        except Exception as e:
            print(f"Error: {e}")
    
    # Display updated results if new students were added
    if len(analyzer.students) > len(sample_data):
        print("\n" + "="*60)
        print("UPDATED ANALYSIS REPORT")
        print("="*60)
        analyzer.display_results()

if __name__ == "__main__":
    main()