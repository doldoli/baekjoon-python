#6-3(2444)

n = int(input())
max_width = 2 * n - 1 
# 반복되는 계산을 변수로 따로 빼서 오버헤드 줄이기

sequence = list(range(1, n+1)) + list(range(n-1, 0, -1))
# i가 1부터 n까지 갔다가 다시 내려오는 시퀀스 생성

for i in sequence:
    num_stars = 2 * i - 1
    star_line = "*" * num_stars

    num_leading_spaces = (max_width - num_stars) // 2
    leading_spaces = " " * num_leading_spaces
# center 사용하면 불필요한 공백 생김. 공백 없는 것을 요구

    print(leading_spaces + star_line)