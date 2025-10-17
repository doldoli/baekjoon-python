'''
개선점
    1. 첫 점을 특별 처리 대신 +- 무한대로 초기화하면 가독성 향상
        -> min_x, max_x = float('inf'), float('-inf')
            min_y, max_y = float('inf'), float('-inf')

    2. 그리고 갱신은 항상 두 줄로 명료하게
        if x < min_x: min_x = x
        if x > max_x: max_x = x
        if y < min_y: min_y = y
        if y > max_y: max_y = y

    3. min, max  등 내장 함수 활용
        min_x = min(min_x, x)
        max_x = max(max_x, x)
        min_y = min(min_y, y)
        max_y = max(max_y, y)

    4. 불필요한 strip() 제거
        - split()은 어차피 공백/개행 무시하기에 strip() 생략 가능

    5. 함수화 & main-guard
        - 테스트 / 재사용 용이
'''

'''
개선 코드
'''
import sys

def solve():
    input = sys.stdin.buffer.readline
    N = int(input())
    min_x = float('inf'); max_x = float('-inf')
    min_y = float('inf'); max_y = float('-inf')

    for _ in range(N):
        x, y = map(int, input().split())
        # 독립 갱신 (가독성↑)
        if x < min_x: min_x = x
        if x > max_x: max_x = x
        if y < min_y: min_y = y
        if y > max_y: max_y = y

    area = (max_x - min_x) * (max_y - min_y)
    print(area)

if __name__ == "__main__":
    solve()
