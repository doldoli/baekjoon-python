#4-10(1546)
import sys

n = int(sys.stdin.readline().strip())
score = list(map(int, input().split()))

max_score = max(score)
for i in range(n):
    score[i] = (score[i] / max_score) * 100

new_avg = sum(score) / n
print(new_avg)