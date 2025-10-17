import sys
grade_arr = []
credit_sum = 0
grade_dict = {"A+": 4.5, "A0": 4.0, "B+": 3.5, "B0": 3.0, "C+": 2.5,
               "C0": 2.0, "D+": 1.5, "D0": 1.0, "F": 0}
               
for _ in range(20):
    raw_line = sys.stdin.readline()
    line_arr = raw_line.strip().split()

    if line_arr[-1] == "P":
        continue

    credit = float(line_arr[1])
    grade_point = grade_dict[line_arr[-1]]

    credit_sum += credit
    grade_arr.append(grade_point * credit)
    
GPA = sum(grade_arr) / credit_sum
print(GPA)