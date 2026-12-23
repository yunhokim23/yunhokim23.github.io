---
title: "[데이터분석기초 3강] 조건문과 반복문"
date: 2026-12-23 09:02:00 +0900
description: "if, for, while, break, continue와 반복 결과 추적"
categories: ["학습기록", "데이터분석기초"]
tags: ["Python", "데이터분석"]
comments: false
---

[전체 강의 목차 및 기말 복습](/posts/data-analysis-review/)

## 1. 조건문

~~~python
score = 82
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
else:
    print("C")
~~~

결과: B. if-elif-else 구조에서는 위부터 검사하여 처음 참인 블록만 실행한다. 독립적인 if 문을 여러 개 작성하면 참인 블록이 모두 실행될 수 있다.

~~~python
n = 12
print(n % 2 == 0)
print(n >= 10 and n < 20)
print(n == 10 or n == 12)
~~~

결과는 세 줄 모두 True이다. 조건에 and를 쓰면 양쪽 모두 참이어야 하고 or는 하나 이상 참이면 된다.

## 2. for와 range

~~~python
print(list(range(4)))
print(list(range(1, 6, 2)))
print(list(range(5, 0, -2)))
total = 0
for i in range(1, 6):
    total += i
print(total)
~~~

~~~text
[0, 1, 2, 3]
[1, 3, 5]
[5, 3, 1]
15
~~~

range(start, stop, step)은 stop을 포함하지 않는다. 시작 생략 시 0, 간격 생략 시 1이다. range는 정수 범위를 표현하는 객체이고 list(range(...))로 리스트를 만든다.

~~~python
for i in range(1, 4):
    for j in range(1, 3):
        print(i, j)
~~~

~~~text
1 1
1 2
2 1
2 2
3 1
3 2
~~~

중첩 반복은 바깥 반복 한 번마다 안쪽 반복 전체를 실행한다.

## 3. while, break, continue

~~~python
i = 0
while i < 5:
    i += 1
    if i == 2:
        continue
    if i == 4:
        break
    print(i, end=" ")
~~~

출력 내용: 1 3 (마지막에 공백 하나). continue는 이번 반복의 남은 부분만 건너뛰며, break는 가장 가까운 반복문 자체를 종료한다. while 조건이 항상 참이면 무한 반복이므로 종료 조건을 반드시 생각한다.

~~~python
total = 0
while True:
    text = input("정수 또는 q: ")
    if text == "q":
        break
    total += int(text)
print(total)
~~~

## 4. 결과를 손으로 추적하는 방법

반복 변수, 누적 변수, 조건 결과, 실제로 출력된 값의 네 가지 열을 만든다. 루프 전에 초기화하고, 루프 내부에서 값이 언제 갱신되는지 확인한다. print를 들여쓴 위치가 달라지면 중간 결과가 출력될 수도 있고 최종 결과만 나올 수도 있다.

