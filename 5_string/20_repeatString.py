#5-7(2675)
import sys

t = int(sys.stdin.readline().strip())

for _ in range(t):
    r, s = input().split()
    
    new_str = []
    for ch in s:
        new_str.append(ch * int(r))
    print(*new_str, sep = "")

'''
    - input() 과 sys.stdin.readline() 혼용시 마지막줄에 대한 출력만 나올 수 있음.
    - sys.stdin.readline() 을 사용한 후 input()을 사용하면, input() 함수가
    표준 입력 버퍼에 남아있는 개행 문자나 기타 공백을 예상과 다르게 처리할 수 있다.
    이로 인해 루프의 첫 반복에서 input()이 제대로 입력 받지 못하거나 빈 문자열을 읽게 되어,
    해당 테스트 케이스에 대한 출력이 없거나 비정상적일 수 있다.

    따라서 입력 처리를 한 가지 방식으로 통일하는 것이 좋다. sys.stdin.readline() 사용
    
'''