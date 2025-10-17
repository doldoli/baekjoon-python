#4-5(10810)
n, m = map(int, input().split())

basket_list = []
for _ in range(n):
    basket_list.append(0)

for _ in range(m):
    i, j, k = map(int, input().split())
    
    sub_list = []
    for _ in range(j-i+1):
        sub_list.append(k)

    basket_list[i-1:j] = sub_list

print(*basket_list)
# *list 로 print에 값을 저장하면 list 의 요소들이 개별 인자로 풀려 print에 전달
# 표준 입력의 작동 방식 -> 한꺼번에 배열로서 값을 전달해도 코드 작동