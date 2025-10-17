import sys
T = sys.stdin.readline
line = T().strip()

for i in range(1, int(line) + 1):
    a, b = map(int, T().split())
    print("Case #" + str(i) + ":", a + b)

'''
import sys
T = sys.stdin.readline  # T는 sys.stdin.readline 이라는 *함수 자체*를 가리킵니다.

line = T().strip()      # T() 를 호출해서 *첫 번째 줄*을 읽고 그 결과를 line에 저장합니다. (예: "5")

for i in range(1, int(line) + 1):
    # 루프 안에서 T() 를 *다시 호출*합니다.
    # 따라서 매번 *새로운 다음 줄*을 읽어옵니다. (예: "1 1", "2 3" 등)
    a, b = map(int, T().split())
    print("Case #" + str(i) + ":", a + b)
'''


'''
import sys
# sys.stdin.readline() 을 *호출*하고, 그 *결과 문자열* (개행문자 제거된) 을 T 에 저장합니다.
T = sys.stdin.readline().strip() # T 는 첫 번째 줄을 읽은 *문자열* 입니다. (예: "5")

for i in range(1, int(T) + 1): # T가 문자열 "5" 이므로 int(T)는 5가 됩니다. 루프는 5번 돕니다.
    # T 는 문자열 "5" 입니다. T.split() 은 문자열 "5" 에 대해 split()을 실행합니다.
    # 결과는 ['5'] 가 됩니다.
    a, b = map(int, T.split())
    # map(int, ['5']) 의 결과는 [5] 와 비슷하게 동작합니다.
    # [5] 를 a 와 b 두 개의 변수에 나누어 담으려고(unpacking) 하므로 에러 발생!
    # ValueError: not enough values to unpack (expected 2, got 1)
    print("Case #" + str(i) + ":", a + b)
'''