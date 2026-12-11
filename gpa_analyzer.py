"""Student Grade / GPA Analyzer
Reads a CSV (course,credits,grade,semester) and prints GPA stats.
Usage: python gpa_analyzer.py grades.csv
"""
import csv
import sys
from collections import defaultdict

# 4.0 scale - edit this if your uni uses a different one
GRADE_POINTS = {
    "A+": 4.0, "A": 4.0, "A-": 3.67,
    "B+": 3.33, "B": 3.0, "B-": 2.67,
    "C+": 2.33, "C": 2.0, "C-": 1.67,
    "D": 1.0, "F": 0.0,
}


def load_courses(path):
    courses = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            grade = row["grade"].strip().upper()
            if grade not in GRADE_POINTS:
                print(f"Skipping {row['course']}: unknown grade '{grade}'")
                continue
            courses.append({
                "course": row["course"].strip(),
                "credits": float(row["credits"]),
                "grade": grade,
                "points": GRADE_POINTS[grade],
                "semester": row["semester"].strip(),
            })
    return courses


def calc_gpa(courses):
    total_credits = sum(c["credits"] for c in courses)
    if total_credits == 0:
        return 0.0
    return sum(c["points"] * c["credits"] for c in courses) / total_credits


def gpa_by_semester(courses):
    groups = defaultdict(list)
    for c in courses:
        groups[c["semester"]].append(c)
    return {sem: calc_gpa(cs) for sem, cs in groups.items()}


def grade_distribution(courses):
    dist = defaultdict(int)
    for c in courses:
        dist[c["grade"]] += 1
    return dict(dist)


def classify(gpa):
    if gpa >= 3.67:
        return "First Class"
    if gpa >= 3.0:
        return "Second Class Upper"
    if gpa >= 2.0:
        return "Second Class Lower"
    return "Below passing standard"


def what_if(courses, target, remaining_credits):
    """GPA needed over remaining credits to hit target CGPA."""
    done = sum(c["credits"] for c in courses)
    current_points = sum(c["points"] * c["credits"] for c in courses)
    needed = (target * (done + remaining_credits) - current_points) / remaining_credits
    return needed


def main():
    if len(sys.argv) < 2:
        print("Usage: python gpa_analyzer.py grades.csv [target_cgpa remaining_credits]")
        sys.exit(1)

    courses = load_courses(sys.argv[1])
    if not courses:
        print("No valid courses found.")
        sys.exit(1)

    cgpa = calc_gpa(courses)
    print(f"\nCGPA: {cgpa:.2f}  ({classify(cgpa)})")
    print(f"Total credits: {sum(c['credits'] for c in courses):.0f}")

    print("\nGPA by semester:")
    for sem, gpa in sorted(gpa_by_semester(courses).items()):
        print(f"  {sem}: {gpa:.2f}")

    print("\nGrade distribution:")
    for grade, count in sorted(grade_distribution(courses).items(),
                               key=lambda x: -GRADE_POINTS[x[0]]):
        print(f"  {grade}: {'#' * count} ({count})")

    best = max(courses, key=lambda c: c["points"])
    worst = min(courses, key=lambda c: c["points"])
    print(f"\nBest: {best['course']} ({best['grade']})")
    print(f"Weakest: {worst['course']} ({worst['grade']})")

    if len(sys.argv) == 4:
        target, remaining = float(sys.argv[2]), float(sys.argv[3])
        needed = what_if(courses, target, remaining)
        print(f"\nTo reach CGPA {target} with {remaining:.0f} credits left, "
              f"you need {needed:.2f} GPA on those credits.")
        if needed > 4.0:
            print("That's above 4.0, so it's not reachable.")


if __name__ == "__main__":
    main()
