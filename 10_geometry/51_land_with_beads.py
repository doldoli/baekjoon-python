import sys

N = int(sys.stdin.readline().strip())

for i in range(N):
    x, y = map(int, sys.stdin.readline().strip().split())
    if i == 0:
        min_x, max_x = x, x
        min_y, max_y = y,y 

    if min_x > x:
        min_x = x
    elif max_x < x:
        max_x = x

    if min_y > y:
        min_y = y
    elif max_y < y:
        max_y = y

width = max_x - min_x
height = max_y - min_y

area = width * height

print(area)