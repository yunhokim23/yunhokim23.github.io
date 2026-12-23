---
title: "[데이터분석기초 4강] 리스트·튜플·딕셔너리·세트"
date: 2026-12-23 09:03:00 +0900
description: "자료구조의 생성과 인덱싱, 정렬, 복사"
categories: ["학습기록", "데이터분석기초"]
tags: ["Python", "데이터분석"]
comments: false
---

[전체 강의 목차 및 기말 복습](/posts/data-analysis-review/)

## 1. 리스트

리스트는 여러 값을 순서대로 보관하며 수정할 수 있다. 첫 원소의 인덱스는 0, 마지막 원소는 -1이다.

~~~python
a = [10, 20, 30, 40, 50]
print(a[0], a[-1])
print(a[1:4], a[:2], a[2:], a[::2], a[::-1])
a[1] = 25
a.append(60)
print(a)
~~~

~~~text
10 50
[20, 30, 40] [10, 20] [30, 40, 50] [10, 30, 50] [50, 40, 30, 20, 10]
[10, 25, 30, 40, 50, 60]
~~~

| 메서드 | 의미 |
|---|---|
| append(x) | 끝에 원소 하나 추가 |
| extend(xs) | 여러 원소를 각각 추가 |
| insert(i, x) | 인덱스 i 위치에 삽입 |
| remove(x) | 값 x의 첫 등장 삭제 |
| pop(i) | 인덱스 i 원소 제거 및 반환 |
| count(x) | 값의 개수 |
| index(x) | 첫 등장 위치 |
| sort() | 원본 정렬, 반환값 None |
| reverse() | 원본의 순서 뒤집기 |
| clear() | 전체 원소 제거 |

sorted(a)는 정렬된 새 리스트를 반환한다. del a[i]는 위치로 삭제한다. 리스트 +는 결합, * 정수는 반복이다.

~~~python
print([1, 2] + [3, 4])
print([1, 2] * 2)
a = [3, 1, 2]
print(sorted(a))
print(a)
~~~

~~~text
[1, 2, 3, 4]
[1, 2, 1, 2]
[1, 2, 3]
[3, 1, 2]
~~~

## 2. 2차원 리스트

~~~python
a = [[1, 2], [3, 4]]
print(a[1][0])
for row in a:
    print(sum(row))
~~~

~~~text
3
3
7
~~~

독립된 내부 리스트를 만들 때는 [[] for _ in range(3)] 형태가 안전하다. [[]] * 3은 같은 내부 리스트에 대한 참조를 반복한다.

## 3. 튜플과 딕셔너리

튜플은 순서가 있으나 원소 대입이 불가능하다. 원소 하나짜리 튜플은 (1,)처럼 쉼표가 필요하다. (1)은 정수이다.

딕셔너리는 키와 값을 연결한다. 키는 중복될 수 없고 기존 키로 대입하면 값이 갱신된다.

~~~python
from operator import itemgetter
d = {"A": 30, "B": 10, "C": 20}
d["D"] = 40
print(d["B"])
print(d.get("E", 0))
print(sorted(d.items(), key=itemgetter(1)))
~~~

~~~text
10
0
[('B', 10), ('C', 20), ('A', 30), ('D', 40)]
~~~

keys(), values(), items()는 각각 키, 값, (키, 값) 쌍을 조회한다. for k in d는 키를 반복한다. key=itemgetter(1)은 정렬 기준으로 쌍의 두 번째 원소(값)를 선택한다. reverse=True로 내림차순 정렬한다.

## 4. 세트, 컴프리헨션과 zip

~~~python
a = {1, 2, 3}
b = {2, 3, 4}
print(sorted(a & b), sorted(a | b))
print(sorted(a - b), sorted(a ^ b))
print([i * i for i in range(1, 5)])
print([i for i in range(10) if i % 2 == 0])
print(list(zip(["A", "B", "C"], [10, 20])))
print(dict(zip(["A", "B"], [10, 20])))
~~~

~~~text
[2, 3] [1, 2, 3, 4]
[1] [1, 4]
[1, 4, 9, 16]
[0, 2, 4, 6, 8]
[('A', 10), ('B', 20)]
{'A': 10, 'B': 20}
~~~

세트는 중복된 값을 제거하고 순서로 접근하지 않는다. 출력 순서가 보장되지 않으므로 예제는 sorted로 확인했다. 빈 세트는 set()이며 {}는 빈 딕셔너리다. zip은 기본적으로 가장 짧은 입력의 길이까지만 묶는다.

## 5. 대입, 얕은 복사, 깊은 복사

~~~python
import copy
original = [[1], [2]]
alias = original
shallow = original[:]
deep = copy.deepcopy(original)
original[0].append(9)
print(alias)
print(shallow)
print(deep)
~~~

~~~text
[[1, 9], [2]]
[[1, 9], [2]]
[[1], [2]]
~~~

단순 대입은 같은 객체를 가리킨다. 리스트 슬라이싱과 copy()는 바깥 리스트만 복사하는 얕은 복사다. 내부까지 독립적으로 복제하려면 deepcopy를 사용한다. 1차원 정수 또는 문자열 리스트에서는 얕은 복사만으로도 각각의 원소 대입이 독립적이다.

