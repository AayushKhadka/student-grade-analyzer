# Student Grade Analyzer
# Author: Ayush Khadka

def analyze_grades(grades):
    if not grades:
        print("No grades provided.")
        return None

    for g in grades:
        if not isinstance(g, (int, float)):
            print(f"Invalid grade: {g}. All grades must be numeric.")
            return None
        if g < 0 or g > 100:
            print(f"Invalid grade: {g}. Grades must be between 0 and 100.")
            return None

    total   = sum(grades)
    average = total / len(grades)
    highest = max(grades)
    lowest  = min(grades)

    sorted_grades = sorted(grades)
    n = len(sorted_grades)
    if n % 2 == 1:
        median = sorted_grades[n // 2]
    else:
        median = (sorted_grades[n // 2 - 1] + sorted_grades[n // 2]) / 2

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
    print("Median:        ", median)
    print("Highest Grade: ", highest)
    print("Lowest Grade:  ", lowest)
    print("Letter Grade:  ", letter)
    print("========================")

    return {
        "total": total,
        "average": average,
        "median": median,
        "highest": highest,
        "lowest": lowest,
        "letter": letter
    }

# --- Run the program ---
student_grades = [98, 65, 87, 78, 61, 45, 32, 100, 99, 85]
analyze_grades(student_grades)
