n, x = map(int, input().split())
num_sequence = list(map(int, input().split()))

result_list = []
for i in num_sequence:
    if i < x:
        result_list.append(str(i))

result = " ".join(result_list)
print(result)

# print(num, end = ' ') 이용 가능
# print() 함수 잘 활용하기 !
# result_list_int 로 저장하고, if result_list_int: print(*result) # 리스트앞에 *를 붙이면 리스트의 요소들이 개별 인자로 풀려서 print 함수에 전달