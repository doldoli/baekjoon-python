x = []
y = []
for _ in range(3):
    width, height = map(int, input().split())
    x.append(width)
    y.append(height)

for i in range(3):
    if x.count(x[i]) == 1:
        x_4 = x[i]
    if y.count(y[i]) == 1:
        y_4 = y[i]

print(x_4, y_4)