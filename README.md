# Student Grade / GPA Analyzer

A small Python CLI that reads your grades from a CSV and gives you:

- CGPA + classification
- GPA per semester
- Grade distribution (text bar chart)
- Best / weakest course
- "What do I need?" calculator for a target CGPA

## Usage

```bash
python gpa_analyzer.py sample_grades.csv
# with a target: reach 3.5 CGPA with 30 credits left
python gpa_analyzer.py sample_grades.csv 3.5 30
```

## CSV format

```
course,credits,grade,semester
Programming Fundamentals,4,A,Sem 1
```

Grades supported: A+, A, A-, B+, B, B-, C+, C, C-, D, F. Edit `GRADE_POINTS` in `gpa_analyzer.py` to match your uni's scale.

## Tests

```bash
pip install pytest
pytest
```

## Ideas to extend

- Export a chart with matplotlib
- Simple GUI with tkinter
- Web version with Flask or Streamlit
