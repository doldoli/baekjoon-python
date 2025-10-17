# collections.Counter 사용
# 빈도수 계산 더 간결하게 가능

from collections import Counter

s = input().upper()

counts = Counter(s)
# ex) s = "Mississipi" -> Counter({'I' : 4, 'S' : 4, 'P' : 1, 'M' : 1})

max_val = 0

max_val = max(counts.values())

most_common_chars = []
for char, count in counts.items():
    if count == max_val:
        most_common_chars.append(char)

if len(most_common_chars) > 1:
    print("?")
elif len(most_common_chars) == 1:
    print(most_common_chars[0])