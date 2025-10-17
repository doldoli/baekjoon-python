'''
해결전략
1. 1부터 N보다 작거나 같은 자연수까지의 자연수 중 N을 나눴을때 0 이 되는 애들을 따로 배열로 저장
2. K번째로 작은 수를 출력해야 하니 배열에서 K-1 인덱스의 수를 출력
'''

N, k = map(int, input().split())
arr = []
for i in range(1, N + 1):
    if (N % i) == 0:
        arr.append(i)

if len(arr) < k:
    print(0)
else: print(arr[k-1])