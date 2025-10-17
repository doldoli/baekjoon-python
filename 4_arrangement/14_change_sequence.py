# 백준 단계별 4-6(10813)
import sys

n, m = map(int, input().split()) # n = 5, m = 4

baskets = list(range(1, n+1))

for _ in range(m):
    i, j = map(int, input().split())
    baskets[i-1], baskets[j-1] = baskets[j-1], baskets[i-1]

print(*baskets) 
# * 연산자는 이터러블 객체의 요소들을 풀어서
# pirnt 함수의 개별 인자로 전달

'''
print(" ".join(map(str, baskets)))
- map(str, baskets) : 리스트의 각 정수 요소를 str() 함수를 이용해 문자열로 반환
- [1, 2, 3]이 ['1', '2', '3'](map 객체)로 바뀜
'''

'''
for i in baskets:
    print(i, end = " ")
'''