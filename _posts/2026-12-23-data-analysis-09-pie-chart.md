---
title: "[데이터분석기초 9강] 데이터 분석 프로젝트: 파이 차트"
date: 2026-12-23 09:08:00 +0900
description: "구성비, labels, colors, autopct, explode, startangle"
categories: ["학습기록", "데이터분석기초"]
tags: ["Python", "데이터분석"]
comments: false
---

[전체 강의 목차 및 기말 복습](/posts/data-analysis-review/)

## 1. 파이 차트의 의미

파이 차트는 전체 중 각 범주가 차지하는 비율을 원의 부채꼴로 표현한다. 값은 일반적으로 음수가 아니어야 하며 전체 합이 양수여야 한다. 전체 합이 100일 필요는 없다. 각 값의 비율은 해당 값 / 전체 합 × 100이며, 부채꼴의 중심각은 비율 × 360도이다.

~~~python
import matplotlib.pyplot as plt

size = [10, 20, 30, 40]
color = ["red", "blue", "green", "pink"]
label = ["A", "B", "C", "D"]

plt.pie(size,
        colors=color,
        labels=label,
        autopct="%.1f%%",
        explode=(0, 0.1, 0, 0),
        startangle=90)
plt.axis("equal")
plt.legend()
plt.show()
~~~

출력 결과: A 10.0%, B 20.0%, C 30.0%, D 40.0%. 첫 부채꼴의 시작점은 12시 방향이며, 기본적으로 반시계 방향으로 그린다. B 부채꼴만 중심에서 반지름의 0.1만큼 떨어진다.

| 옵션 | 기능 |
|---|---|
| x (첫 인수) | 각 조각의 값 |
| colors | 범주별 색 목록 |
| labels | 범주별 이름 |
| autopct='%.1f%%' | 소수 첫째 자리까지 퍼센트 표시 |
| explode | 조각별 중심에서 떨어질 거리 비율 |
| startangle=90 | 양의 x축에서 반시계로 90도 회전한 위치에서 시작 |
| plt.axis('equal') | x와 y의 스케일을 동일하게 설정 |
| plt.legend() | 색상과 범주가 대응되는 범례 표시 |

size, color, label은 예제에서 정의한 변수 이름이지 pie()의 키워드 인수 이름이 아니다. 따라서 x=size, colors=color, labels=label은 가능하지만 size=..., color=..., label=...은 pie의 해당 인수 이름과 다르다. explode에도 =가 필요하다.

pie의 labels는 조각 주변에 이름을 표시한다. legend()는 별도의 색상 표시와 범주 이름으로 이루어진 범례를 추가한다. 일반 plot에서 label만 지정하면 범례가 자동으로 표시되는 것은 아니다.

## 2. 성별 인구 비율 계산

8강의 성별 연령 배열에서 합계를 계산해 파이 차트를 만든다. 아래 수치는 가상의 예제이다.

~~~python
import numpy as np
import matplotlib.pyplot as plt

male = np.array([45, 55, 60])
female = np.array([50, 52, 58])
size = [male.sum(), female.sum()]
print(size[0], size[1])

plt.pie(size, labels=["Male", "Female"],
        colors=["crimson", "darkcyan"],
        autopct="%.1f%%", startangle=90)
plt.title("Population by sex")
plt.legend()
plt.show()
~~~

~~~text
160 160
~~~

그래프는 50.0%씩 두 조각으로 나뉜다. 인구 피라미드를 위해 남성 값을 음수로 만든 배열을 그대로 파이 차트에 사용하지 않는다. 양의 인구 총합을 사용한다. 연령별 인구 CSV에서는 헤더를 보고 남녀 연령 열을 슬라이싱한 후 합계를 구하며, 총계 열을 연령별 값과 중복으로 더하면 안 된다.

## 3. 그래프 선택 기준

| 그래프 | 쓰는 상황 |
|---|---|
| plot | 시간 변화, 연속적 추세 |
| hist | 수치 자료의 빈도 분포 |
| boxplot | 중앙값, 사분위수, 이상치 후보 |
| bar / barh | 범주별 값 비교 |
| pie | 전체에 대한 범주별 구성비 |

그래프를 나누어 배치하는 plt.subplot(1, 2, 1)은 전체 1행 2열 중 첫 번째 영역을 선택한다. 이는 그래프 배치 방법을 이해하기 위한 참고 개념이며, 이 학기 기말고사 기록의 본 범위는 9강의 파이 차트까지이다.

## 4. 정리

초기 데이터에서 필요한 열을 추출하고, 문자열을 숫자로 바꾸며, 필요에 따라 NumPy로 연산한 다음 적합한 그래프를 선택한다. 파이 차트의 크기, 색상, 라벨, 분리 옵션은 서로 같은 범주 순서에 맞춰 지정한다. 그래프를 읽을 때는 값과 비율, 범례, 제목이 무엇을 의미하는지 함께 확인한다.

