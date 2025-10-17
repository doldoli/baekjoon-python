# 6-2(3003)

#1
pieces = input().split() #["0", "1", "2", "2", "2", "7"], 0, 1 -> 1/ 2, 3, 4 -> 2/ 5 -> 8
pieces_int = list(map(int, pieces))

for i in pieces_int: # range 나눠서, for 내부에서 i 값에 조건 걸기, 반복문 실행 횟수에 따른 조건문 추가
    needed_pieces = [1 - item for item in pieces_int[0:2]] +\
                     [2 - item for item in pieces_int[2:5]] +\
                     [8 - item for item in pieces_int[5:6]]
print(needed_pieces)

#2 
pieces = input().split()
pieces_int = list(map(int, pieces))
correct_pieces = [1, 1, 2, 2, 2, 8]

needed_pieces = [cp_item - p_item for cp_item, p_item\
                  in zip(correct_pieces, pieces_int)]
#zip 함수는 여러 개의 이터러블에서 요소를 하나씩 짝찌어 줌

print(*needed_pieces)

'''
참고.
needed_pieces = [correct_pieces[i] - pieces_int[i] for i in range(len(pieces_int))]
'''