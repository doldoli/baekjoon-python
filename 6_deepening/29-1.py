import sys

grade_dict = {
    "A+": 4.5, "A0": 4.0,
    "B+": 3.5, "B0": 3.0,
    "C+": 2.5, "C0": 2.0,
    "D+": 1.5, "D0": 1.0,
    "F": 0.0
}

total_score = 0.0 # 학점 x 과목평점 누적
credit_sum = 0.0 # 학점 누적

for _ in range(20):
    name, credit_str, grade = sys.stdin.readline().strip().split()

    if grade == "P":
        continue

    credit = float(credit_str)
    grade_point = grade_dict[grade]

    total_score += credit * grade_point
    credit_sum += credit

GPA = total_score / credit_sum
print(GPA)