import sys

for line in sys.stdin: 
    #sys.stdin 은 file object 이며, 마지막 바이트까지 다 읽고 다음 읽기를 시도할 때 EOF 상태가 됨.
    processed_line = line.strip()
    print(processed_line)

'''
while True:
    try:
        print(input())
    except: EOFError:
        break
'''