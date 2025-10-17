#include <iostream>

const char* triangle(int a, int b, int c) {
    if (a+b+c != 180) return "Error";

    else if (a == 60 && b == 60 && c == 60) return "Equilateral";

    else if (a == b || b == c || a == c) return "Isosceles";

    return "Scalene";
}

int main() {
    int a{}, b{}, c{};
    std::cin >> a >> b >> c;
    std::cout << triangle(a, b, c) << '\n';
}

/*
1. const char*을 사용하는 이유
    - 반환 타입인 const char*은 변경할 수 없는 문자열의 주소를 반환
    - C++에서 문자열 리터럴은 읽기 전용 메모리에 있고 수정 불가능한 값이기에 const char*로 이 문자열의 시작 주소 반환
    - C++ 에서 컴파일시 "Error" 와 같은 문자열은 고정된 값으로 파일에 기록되고, 실행 시점에 이 기록된 값을 읽기 전용 속성으로 메모리에 기록됨
    - 반환값을 사용할 떄는 시작 주소부터 끝까지 읽음. 널 종료 문자\0을 만나기 전까지
*/