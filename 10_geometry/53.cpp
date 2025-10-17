#include <iostream>
int getMaxLength(const int& a, const int& b, const int& c) {
    int max = a;
    if (max < b) max = b;
    if (max < c) max = c;
    
    return max;
}
const char* triangle(const int& a, const int& b, const int& c) {
    int maxLength = getMaxLength(a, b, c);
    if ((a+b+c - maxLength) <= maxLength) return "Invalid";

    if (a == b && b == c) return "Equilateral";

    if (a != b && b != c && a != c) return "Scalene";

    return "Isosceles";
}

int main() {
    int a{}, b{}, c{};
    std::cin >> a >> b >> c;
    std::cout << triangle(a, b, c) << std::endl;

    while(1) {
        std::cin >> a >> b >> c;

        if (a==0 && b == 0 && c == 0) return 0;

        std::cout << triangle(a, b, c) << std::endl;
    }
}

/*
피드백
    1. 매개변수 전달 방식 (triangle 함수)
        - a, b, c,가 작은 정수일 때 const int& 참조는 오히려 레퍼런스 바인딩 비용, 가독성 면에서 부정적인 측면
        - 따라서 작은 정수에 대해서는 int a, int b, int c로 인자 받는 것이 권장됨

    2. 이름 충돌
        - max라는 키워드는 <algorithm>의 std::max나 매크로 max와 충돌 가능
        - 따라서 로컬 변수 이름을 mx나 maxLen 등으로 잡는 것이 권장

    3. 표준 라이브러리 활용
        -getMaxLength 대신 std::max({a, b, c}) 사용 가능
        - 혹은 정렬 std::array<int,3> s{a,b,c}; 
            sort(s.begin(), s.end()) 사용 가능

    4. 입출력 루프 구조 
        - while(std::cint >> a >> b >> c) {
        ~~~
        }
        로 간결하게 로직 구현 가능
        

    5. 문자열을 반환값으로 가질 때 const char* 괜찮음
        - But, std::string 혹은 std::string_view 사용 가능
        - 혹은 enum class Kind { Invalid, Equilateral, Isosceles, Scalene} 을 반환하고 출력은 별도 함수에서 담당하게 분리 가능
*/

/*
학습
    1. while() 조건식 안에 연산식을 넣으면 연산이 먼저 수행되고 bool 값으로 평가된다.
        - while(cin >> a >> b >> c) 
        - cin 연산이 모두 수행되고 최종 return 값은 cin이기에, 정상적으로 연산을 수행했으면 true, 아니면 false

    2. 배열
        - C언어 스타일 배열
            - int arr[3] = {3, 5, 7};
            - int: 배열의 타입, arr: 배열의 이름, [3]: 배열의 크기, {3,5,7}: 초기값
            - 인덱스 접근 arr[0], arr[1], arr[2]
            - 여기서 arr은 실제 객체가 아니기에 복사나 대입이 안 되고, 크기도 따로 알 수 없음

        - C++ 표준 배열 클래스
            - #include <array>
            - std::array<int, 3> arr = {3, 5, 7};
                - std::array: C++ 표준 배열 클래스
                - <int, 3>: 정수 타입 3개짜리 배열
                - arr: 배열의 이름
                - {3, 5, 7}: 초기값 리스트

        - 정렬
            -std::sort() -> <alogrithm> 헤더에 있음
            - sort(s.begin(), s.end())
                - s.begin() -> 배열의 시작 주소 (첫 번째 원소)
                - s.end() -> 배열의 끝 다음을 가리킴
                - 즉, 이는 [s.begin(), s.end()] 구간의 모든 원소를 정렬ㄴ
*/

/*
개선 코드

#include<bits/stdc++.h>
using namespace std;

string_view triangle(int a, int b, int c) {
    array<int,3> s{a,b,c};
    sort(s.begin(), s.end());

    if(s[2] >= s[0] + s[1]) return "Invalid";

    int kinds = set<int>(s.begin(), s.end()).size();
    if (kinds == 1) return "Equilateral";
    if (kinds == 2) return "Isosceles";
    return "Scalene";
}

int main() {
    ios::sync_whith_stdio(false);
    cin.tie(nullptr);

    int a, b, c;
    while (cin >> a >> b >> c) {
        if (a==0 && b==0 && c== 0) break;
        cout << triangle(a,b,c) << '\n';
    }
}
*/