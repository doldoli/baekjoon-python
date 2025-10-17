n, base = map(int, input().split())
digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
res_ls = []

while n > 0:
    r = digits[n % base]
    res_ls.append(r)
    n //= base # 다음 몫으로 갱신

# 반복 조건: n > 0, 즉, 몫이 0일 때 종료
res = reversed(res_ls)
print(*res, sep = '')

'''
개선점:
1. print(''.join(reversed(res_ls))) 가 더 가독성과 명시성 측면에서 선호됨
2. 실무에서는 함수화로 사용 가능
'''