#5-2(10809)
s = input()

ch_list = []
for aski in range(97, 123):
    ch_list.append(chr(aski))

index_list = []
for ch in ch_list:
    index_list.append(s.find(ch))

print(*index_list)