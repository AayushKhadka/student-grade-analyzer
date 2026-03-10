# Student Grade Analyzer

A simple Python utility to analyze student grades and generate comprehensive grade reports.

## Description

The Student Grade Analyzer processes a list of numeric grades and computes various statistics including total, average, highest, lowest, and assigns a corresponding letter grade based on the average score.

## Features

- Calculate total and average grades
- Identify highest and lowest scores
- Assign letter grades (A-F) based on average
  - A: 90-100
  - B: 80-89
  - C: 70-79
  - D: 60-69
  - F: Below 60
- Display formatted grade report

## Installation

No external dependencies required. Python 3.6+ is recommended.

```bash
# Clone or download the project
cd grades

# Run the script
python3 grades.py
```

## Usage

```python
from grades import analyze_grades

# Define a list of grades
student_grades = [98, 65, 87, 78, 61, 45, 32, 100, 99, 85]

# Analyze the grades
analyze_grades(student_grades)
```

## Example Output

```
===== Grade Report =====
Grades:         [98, 65, 87, 78, 61, 45, 32, 100, 99, 85]
Total:          750
Average:        75.0
Highest Grade:  100
Lowest Grade:   32
Letter Grade:   C
========================
```

## Author

Ayush Khadka

## License

MIT
