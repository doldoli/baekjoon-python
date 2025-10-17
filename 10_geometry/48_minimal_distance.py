x, y, w, h = map(int, input().split())

if x >= w - x:
    width = w - x
else:
    width = x

if y >= h - y:
    height = h - y
else:
    height = y

if width >= height:
    print(height)
else:
    print(width)