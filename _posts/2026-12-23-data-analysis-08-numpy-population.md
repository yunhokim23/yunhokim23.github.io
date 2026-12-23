---
title: "[데이터분석기초 8강] NumPy와 인구 데이터 분석"
date: 2026-12-23 09:07:00 +0900
description: "난수·배열·벡터 연산·마스크·인구 피라미드"
categories: ["학습기록", "데이터분석기초"]
tags: ["Python", "데이터분석"]
comments: false
---

[전체 강의 목차 및 기말 복습](/posts/data-analysis-review/)

## 1. NumPy와 난수

NumPy의 핵심 자료형 ndarray는 같은 자료형을 중심으로 다차원 배열을 효율적으로 처리한다. 배열 전체에 산술 연산, 비교, 수학 함수를 적용할 수 있다.

~~~python
import random
import numpy as np

print(random.randint(1, 6))
print(np.random.rand(3))
print(np.random.randint(1, 7, size=3))
print(np.random.choice(10, 6, replace=False))
~~~

난수 출력값은 실행마다 달라질 수 있다.

| 함수 | 범위/역할 |
|---|---|
| random.random() | 실수 0 이상 1 미만 하나 |
| random.randint(1, 6) | 정수 1~6, 마지막 포함 |
| np.random.rand(3) | 0 이상 1 미만 균등 실수 3개 |
| np.random.rand(2, 3) | 2행 3열의 균등 실수 배열 |
| np.random.randint(1, 7, size=3) | 정수 1~6에서 3개, 7 제외 |
| np.random.choice(10, 6, replace=False) | 0~9에서 중복 없이 6개 |
| np.random.choice([10, 20, 30], 4) | 후보 중 4개, 기본 중복 허용 |
| np.random.choice(3, 5, p=[0.2, 0.3, 0.5]) | 지정한 확률로 5개 |

replace=True는 복원 추출, False는 비복원 추출이다. False이면 후보 수보다 많이 뽑을 수 없다. p는 후보별 뽑힐 확률이며 합이 1이어야 한다. 재현성이 필요한 실험에서는 시드를 설정하고 동일한 난수 생성기와 환경을 사용한다. 현대 NumPy에서는 np.random.default_rng(42)도 이용할 수 있다.

## 2. 배열 생성 및 출력

~~~python
import numpy as np

a = np.array([1, 2, 3, 4])
print(a)
print(a[1], a[-1])
print(a[1:])
print(np.zeros(4))
print(np.ones(3))
print(np.ones(4, dtype=int))
print(np.eye(3))
~~~

~~~text
[1 2 3 4]
2 4
[2 3 4]
[0. 0. 0. 0.]
[1. 1. 1.]
[1 1 1 1]
[[1. 0. 0.]
 [0. 1. 0.]
 [0. 0. 1.]]
~~~

ndarray는 Python 리스트와 다른 자료형이다. ndarray를 print할 때 원소 사이가 공백으로 표시되는 것이 일반적이며, 리스트처럼 쉼표가 보이지 않는다. ndarray의 repr 또는 노트북 표현은 쉼표를 보여줄 수 있다. 실수 1.은 1.0이라는 의미다. 배열 출력 형식은 자료형·값의 폭·출력 설정에 따라 달라진다.

zeros, ones, eye의 기본 dtype은 실수형이다. eye(n)는 주대각선이 1이고 나머지는 0인 n×n 배열을 만든다. dtype=int로 정수형을 지정할 수 있다.

~~~python
print(np.zeros(3) + 8)
print(np.ones(4) * 5)
print(np.arange(1, 10, 2))
print(np.arange(0, 1, 0.25))
print(np.linspace(0, 10, 3))
print(np.sqrt(np.array([4, 9, 16])))
~~~

~~~text
[8. 8. 8.]
[5. 5. 5. 5.]
[1 3 5 7 9]
[0.   0.25 0.5  0.75]
[ 0.  5. 10.]
[2. 3. 4.]
~~~

arange(start, stop, step)은 간격으로 배열을 만들며 정수 간격의 경우 stop은 포함하지 않는다. 실수 간격은 부동소수점 오차에 주의한다. linspace(start, stop, num)은 원소 개수로 나누며 기본적으로 양 끝을 포함한다. sqrt는 입력값 각각의 제곱근을 구한다. 세 함수는 배열 등을 반환하며 arange가 리스트를 반환하는 것은 아니다.

## 3. 리스트 연산과 배열 연산

~~~python
a = [1, 2, 3]
b = np.array(a)
print(a * 2)
print(b * 2)
print(b + 2)
print(b ** 2)
print(np.array([1, 2, 3]) + np.array([10, 20, 30]))
print(b / 2)
~~~

~~~text
[1, 2, 3, 1, 2, 3]
[2 4 6]
[3 4 5]
[1 4 9]
[11 22 33]
[0.5 1.  1.5]
~~~

배열 연산은 원소별 계산이 기본이다. 스칼라 연산은 모든 원소에 적용되고, 서로 다른 모양의 배열은 브로드캐스팅 규칙을 만족해야 한다.

~~~python
a = np.array([[1, 2], [3, 4]])
print(a.shape)
print(a.ndim, a.size)
print(a[1, 0])
print(a.sum(axis=0))
print(a.sum(axis=1))
~~~

~~~text
(2, 2)
2 4
3
[4 6]
[3 7]
~~~

## 4. 마스크와 조건 검색

~~~python
a = np.arange(-5, 5)
print(a)
print(a < 0)
print(a[a < 0])
print(a[abs(a) > 3])
print(a[(a < 0) & (a > -3)])
print(a[(a == -4) | (a == 4)])
~~~

~~~text
[-5 -4 -3 -2 -1  0  1  2  3  4]
[ True  True  True  True  True False False False False False]
[-5 -4 -3 -2 -1]
[-5 -4  4]
[-2 -1]
[-4  4]
~~~

비교 결과는 bool 배열이다. 배열[마스크]는 True에 해당하는 원소만 골라 새로운 배열을 만든다. 배열 조건을 조합할 때는 괄호로 개별 조건을 감싸고 & (AND), | (OR), ~ (NOT)를 사용한다. 일반적인 Python and/or는 배열 전체의 원소별 조건에 적합하지 않다.

## 5. 수학 함수와 그래프

~~~python
import matplotlib.pyplot as plt

x = np.arange(0, 5, 0.2)
plt.plot(x, x, "r--")
plt.plot(x, x ** 2, "bs")
plt.plot(x, x ** 3, "g^")
plt.show()

x = np.linspace(-np.pi, np.pi, 200)
plt.plot(x, np.sin(x), label="sin")
plt.plot(x, np.cos(x), label="cos")
plt.legend()
plt.show()
~~~

NumPy 배열 덕분에 각 x에 대한 y의 값을 반복문 없이 계산할 수 있다. sqrt, sin, cos, abs 등의 함수도 원소별로 적용된다.

## 6. 우리 동네 인구 구조

인구 데이터는 지역명, 총인구, 연령구간합계, 0세부터 연령별 인구 등이 열에 있을 수 있다. 아래는 열 구성 설명을 위한 가상 3개 연령 데이터다(실제 인구가 아니다).

~~~csv
지역,총인구,연령구간합계,0세,1세,2세
가상동,330,330,100,110,120
나무동,315,315,95,105,115
~~~

~~~python
import csv
import numpy as np
import matplotlib.pyplot as plt

with open("age.csv", encoding="utf-8", newline="") as f:
    data = csv.reader(f)
    next(data)
    for row in data:
        if row[0] == "가상동":
            result = []
            for i in row[3:]:
                result.append(int(i.replace(",", "")))
            home = np.array(result)
            break
    else:
        raise ValueError("지역 없음")

print(result)
print(home)
plt.bar(range(len(home)), home)
plt.show()
~~~

~~~text
[100, 110, 120]
[100 110 120]
~~~

row[3:]은 네 번째 열부터 마지막 열까지이다. CSV 숫자에 천 단위 쉼표가 있으면 문자열에서 쉼표를 제거한 후 int로 변환한다. 원소가 이미 숫자 형태로 정리되어 있다면 np.array(row[3:], dtype=int)로 한꺼번에 변환할 수 있다.

plt.bar(x, height)는 수직 막대, plt.barh(y, width)는 수평 막대다. 0세부터 100세 이상까지 열이 101개라면 range(101)을 사용할 수 있지만 실제 헤더/배열 길이를 확인해야 한다.

## 7. 성별 인구 피라미드

~~~python
import matplotlib.pyplot as plt
import numpy as np

male = np.array([45, 55, 60])
female = np.array([50, 52, 58])
age = np.arange(len(male))

plt.barh(age, -male, label="Male")
plt.barh(age, female, label="Female")
plt.axvline(0, color="k")
plt.yticks(age)
plt.legend()
plt.show()
~~~

음수는 그래프의 왼쪽 방향에 표시하기 위한 표현이다. 실제 남성 인구가 음수라는 의미가 아니다. CSV에서 성별 열을 사용할 때는 총계·연령구간합계와 실제 연령별 열을 구분하고, 역방향으로 저장한 리스트는 reverse()하여 연령 순서를 맞춘다.

