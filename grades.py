# Student Grade Analyzer
# Author: Ayush Khadka

def analyze_grades(grades):
    total   = sum(grades)
    average = total / len(grades)
    highest = max(grades)
    lowest  = min(grades)

    if average >= 90:
        letter = "A"
    elif average >= 80:
        letter = "B"
    elif average >= 70:
        letter = "C"
    elif average >= 60:
        letter = "D"
    else:
        letter = "F"

    print("===== Grade Report =====")
    print("Grades:        ", grades)
    print("Total:         ", total)
    print("Average:       ", average)
    print("Highest Grade: ", highest)
    print("Lowest Grade:  ", lowest)
    print("Letter Grade:  ", letter)
    print("========================")

# --- Run the program ---
student_grades = [98, 65, 87, 78, 61, 45, 32, 100, 99, 85]
analyze_grades(student_grades)