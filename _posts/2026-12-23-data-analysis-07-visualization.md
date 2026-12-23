---
title: "[데이터분석기초 7강] Matplotlib와 데이터 시각화"
date: 2026-12-23 09:06:00 +0900
description: "기온 꺾은선, 주사위 히스토그램, 월별 상자그림"
categories: ["학습기록", "데이터분석기초"]
tags: ["Python", "데이터분석"]
comments: false
---

[전체 강의 목차 및 기말 복습](/posts/data-analysis-review/)

## 1. 기본 그래프와 옵션

Matplotlib은 그래프와 그림을 작성하는 외부 라이브러리다. pyplot을 plt로 가져온다. 함수를 호출한 후 show()로 화면에 표시한다. savefig()는 그림 파일로 저장한다.

~~~python
import matplotlib.pyplot as plt

plt.plot([1, 2, 3], [3, 5, 4], color="skyblue", label="Series A")
plt.plot([1, 2, 3], [2, 4, 6], "k--", label="Series B")
plt.title("Daily values")
plt.xlabel("Day")
plt.ylabel("Value")
plt.legend()
plt.grid(True)
plt.show()
~~~

첫 번째 선은 하늘색, 두 번째 선은 검은색 점선이다. x를 생략하면 0부터 시작하는 위치를 x값으로 사용한다. x와 y의 길이는 맞아야 한다.

| 옵션 | 뜻 |
|---|---|
| color='pink' | 색상 이름 지정 |
| label='Series A' | 범례에 사용할 이름 |
| plt.legend() | 범례 표시 |
| linestyle='--' | 점선 |
| marker='o' | 원형 마커 |
| linewidth=2 | 선 굵기 |
| plt.xlim(), plt.ylim() | 축 범위 |
| plt.title(), xlabel(), ylabel() | 제목과 축 이름 |

plot의 위치 인자인 fmt에서는 'r--', 'ko'처럼 색·선·마커 약어를 조합한다. 검정 k, 파랑 b, 빨강 r, 초록 g, 노랑 y, 자홍 m, 청록 c, 흰색 w이다. pink의 약어로 p를 쓰면 안 된다(p는 오각형 마커). 'pink'처럼 색 이름을 단독 포맷 문자열로 쓸 수 있는 경우도 있지만, 긴 색상 이름은 color='pink'가 명확하다. 한글은 설치된 글꼴 설정이 필요할 수 있으며 Windows에서는 Malgun Gothic을 사용하는 예가 있다.

## 2. 기온 변화 그래프

6강의 가상 weather.csv를 이용한다.

~~~python
import csv
import matplotlib.pyplot as plt

dates, highs, lows = [], [], []
with open("weather.csv", encoding="utf-8", newline="") as f:
    data = csv.reader(f)
    next(data)
    for row in data:
        if len(row) < 5 or not row[-1].strip() or not row[-2].strip():
            continue
        if row[0].split("-")[1] == "08":
            dates.append(row[0])
            highs.append(float(row[-1]))
            lows.append(float(row[-2]))

plt.plot(dates, highs, color="r", label="High")
plt.plot(dates, lows, color="b", label="Low")
plt.legend()
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()
~~~

공공데이터에서 특정 월·일을 여러 해에 걸쳐 비교하려면 [1]로 월, [2]로 일을 검사하고, 연도별 x축과 값을 동일한 행에서 모아야 한다.

## 3. 히스토그램과 주사위

히스토그램은 수치 범위를 구간(bin)으로 나누고 각 구간에 포함되는 값의 빈도를 표현한다. 막대그래프는 개별 범주와 그 값을 대응시키는 용도다.

~~~python
import random
import matplotlib.pyplot as plt

rng = random.Random(42)
dice = [rng.randint(1, 6) for _ in range(1000)]
plt.hist(dice, bins=[0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5], rwidth=0.9)
plt.xticks(range(1, 7))
plt.show()
~~~

random.randint(1, 6)은 1과 6을 모두 포함한다. bins=6은 6개의 구간을 만든다는 뜻이다. 정수 주사위 눈마다 정확히 한 구간으로 표시하려면 위처럼 구간 경계를 명시할 수 있다. bins에는 구간 개수나 경계 시퀀스를 전달한다.

## 4. 상자그림(boxplot)

| 요소 | 뜻 |
|---|---|
| 상자 아래 | 1사분위수 Q1(25%) |
| 상자 중앙선 | 중앙값(50%) |
| 상자 위 | 3사분위수 Q3(75%) |
| IQR | Q3 - Q1 |
| 수염 | 기본값에서 Q1-1.5IQR ~ Q3+1.5IQR 범위의 실제 관측값까지 |
| 바깥 점 | 해당 경계 밖의 이상치 후보 |

~~~python
jan = [-5, -3, -2, 0, 1, 2, 3]
aug = [25, 26, 28, 29, 31, 33, 45]
plt.boxplot([jan, aug], showfliers=False)
plt.xticks([1, 2], ["January", "August"])
plt.show()
~~~

showfliers=False는 이상치 점을 화면에서 숨기는 옵션일 뿐 원본 데이터를 삭제하지 않는다. boxplot은 여러 리스트를 묶어 전달하면 리스트마다 별도 상자를 만든다.

## 5. 월별 기온 분포를 만들기

~~~python
import csv
import matplotlib.pyplot as plt

months = [[] for _ in range(12)]
with open("weather.csv", encoding="utf-8", newline="") as f:
    data = csv.reader(f)
    next(data)
    for row in data:
        if len(row) < 5 or not row[-1].strip():
            continue
        month = int(row[0].split("-")[1])
        months[month - 1].append(float(row[-1]))

print(months[0])
print(months[7])
plt.boxplot(months, showfliers=False)
plt.xlabel("Month")
plt.show()
~~~

~~~text
[2.5]
[35.2, 36.5]
~~~

가상 CSV에는 1월과 8월만 있으므로 다른 월은 빈 리스트다. 실제 분석에서는 관측치가 충분한 데이터로 분포를 비교한다. 같은 월의 두 날짜가 있다고 해서 값 하나로 합치지 않는다. 월별 분포에는 해당 월의 모든 일별 값이 필요하다. [[]] * 12처럼 만들지 않고 리스트 컴프리헨션으로 12개의 독립된 리스트를 생성한다.

