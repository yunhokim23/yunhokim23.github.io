---
title: "[데이터분석기초] 1~9강 중간·기말 학습 기록 총정리"
date: 2026-12-23 09:10:00 +0900
description: "파이썬 기초부터 파일·CSV, 공공데이터, NumPy, 파이 차트까지의 복습 목차와 오답 정리"
categories: ["학습기록", "데이터분석기초"]
tags: ["Python", "데이터분석", "NumPy", "Matplotlib"]
comments: false
---

## 학습 범위와 활용 방법

2026학년도 2학기 데이터분석기초를 공부한 내용의 복습 기록이다. 1강부터 4강까지는 파이썬 입문과 중간고사 내용, 5강부터 9강의 파이 차트까지는 기말고사 내용이다. 강의 목차와 공부하며 정리한 개념·오류를 기반으로 새 예제와 실행 결과를 구성했다. 원본 강의 PDF, 녹음 및 실제 시험지 전체를 전재한 자료는 아니다.

## 강의별 목록

- [제1강: 파이썬 시작하기](/posts/data-analysis-01-python-intro/) — 프로그래밍 언어, 실행 환경, 라이브러리의 차이
- [제2강: 변수와 데이터형·연산자·출력](/posts/data-analysis-02-python-basics/) — 계산기와 출력 형식으로 자료형 이해하기
- [제3강: 조건문과 반복문](/posts/data-analysis-03-control-flow/) — if, for, while, break, continue와 반복 결과 추적
- [제4강: 리스트·튜플·딕셔너리·세트](/posts/data-analysis-04-data-structures/) — 자료구조의 생성과 인덱싱, 정렬, 복사
- [제5강: 파일 입출력과 CSV](/posts/data-analysis-05-file-csv/) — read 계열, 파일 모드, 문자열 정제, CSV 저장을 실습
- [제6강: 공공데이터 수집과 기온 분석](/posts/data-analysis-06-public-data/) — CSV 헤더, 결측치, 최대값, 날짜 분리
- [제7강: Matplotlib와 데이터 시각화](/posts/data-analysis-07-visualization/) — 기온 꺾은선, 주사위 히스토그램, 월별 상자그림
- [제8강: NumPy와 인구 데이터 분석](/posts/data-analysis-08-numpy-population/) — 난수·배열·벡터 연산·마스크·인구 피라미드
- [제9강: 데이터 분석 프로젝트: 파이 차트](/posts/data-analysis-09-pie-chart/) — 구성비, labels, colors, autopct, explode, startangle

## 실행 가능한 종합 실습

[실습 코드 및 실행 안내](https://github.com/yunhokim23/yunhokim23.github.io/tree/main/study/data-analysis-basics)를 내려받아 실행하면 가상 기온 CSV 작성, 읽기, 결측치 처리, 월별 기온 분석, NumPy 연산, 연령별 인구 막대그래프, 파이 차트를 한 번에 확인할 수 있다.

~~~bash
python -m pip install numpy matplotlib
python study/data-analysis-basics/examples.py
~~~

## 기말 이후 복습할 핵심 차이

| 비교 대상 | 구별할 내용 |
|---|---|
| read / readline / readlines | 남은 전체 문자열 / 한 줄 문자열 / 남은 줄들의 리스트 |
| print / write | 화면 출력(기본 개행) / 파일 쓰기(자동 개행 없음) |
| end="" / sep="" | 끝에 덧붙일 문자 없음 / 인수 사이 구분자 없음 |
| split / join | 문자열 분리하여 리스트 / 문자열 원소 결합하여 문자열 |
| strip | 양쪽의 공백·개행 제거, 가운데 공백 보존 |
| r / w / a / rb / wb | 읽기 / 기존 내용 삭제 후 쓰기 / 추가 / 이진 읽기 / 이진 쓰기 |
| csv.reader / csv.writer | 행 읽기 반복자 / 행 기록 객체 |
| writerow / writerows | 한 행 / 여러 행 기록; 파일 유지 여부는 모드로 결정 |
| next(data) | 실제 행 하나 소비 |
| int / float | 22 / 22.0 |
| list / ndarray | 리스트 반복과 결합 / 배열 원소별 산술 |
| range / arange / linspace | 정수 범위 / 배열 간격 / 배열 원소 수 |
| rand / randint / choice | 0~1 미만 실수 / 지정 범위 정수 / 후보 추출 |
| random.randint / np.random.randint | 마지막 포함 / high 제외 |
| replace=False | 복원하지 않고 추출, 후보가 서로 다른 경우 중복 없음 |
| plot / hist / boxplot / bar / pie | 추세 / 빈도 / 분포 요약 / 범주 비교 / 구성비 |
| labels / legend | 이름 지정 / 별도 범례 표시 |
| showfliers=False | 이상치 표시만 숨김 |
| colors / labels / explode | 파이 차트의 키워드 인수 이름 확인 |

## 오답을 줄이는 연습 문제와 풀이

### 1. 출력 형식과 문자열

~~~python
print(["A\n", "B\n"])
print("A", "B", sep=":", end="!")
print()
print("서울, 부산,제주".split(","))
print(",".join(["서울", "부산"]))
print(len("   ".strip()) != 0)
~~~

정답:

~~~text
['A\n', 'B\n']
A:B!
['서울', ' 부산', '제주']
서울,부산
False
~~~

리스트 출력은 원소의 표현을 보여주고 문자열 개행을 실제 줄바꿈으로 바꾸지 않는다. split(",")은 쉼표 다음 공백까지 없애지는 않는다.

### 2. 읽기 위치와 파일 모드

파일이 "A\nB\nC\n"일 때 readline()을 한 번 한 뒤 readlines()를 실행하면?

정답: ['B\n', 'C\n']. 첫 줄은 이미 소비되었다. open(..., "w")는 파일을 열 때 이전 내용을 지우며, writerow가 이전 파일 내용을 보존하는 기능은 아니다. 이진 복사의 모드는 각각 rb, wb이다. close의 핵심은 열린 자원의 반환이며 쓰기 시 버퍼 처리도 포함한다.

### 3. 날짜 처리와 비교

~~~python
row = ["2026-08-03", "108", "31.0"]
print(row[0].split("-")[1])
print(int(row[0].split("-")[1]) - 1)
row[-1] = float(row[-1])
print(row)
~~~

~~~text
08
7
['2026-08-03', '108', 31.0]
~~~

월 문자열을 정수로 변환한 뒤 1을 빼야 월별 배열의 인덱스로 쓸 수 있다.

### 4. 배열 출력

~~~python
import numpy as np
print([1, 2, 3] * 2)
print(np.array([1, 2, 3]) * 2)
print(np.array([1, 2, 3], dtype=float) * 2)
print(np.arange(-3, 4)[np.arange(-3, 4) < 0])
~~~

~~~text
[1, 2, 3, 1, 2, 3]
[2 4 6]
[2. 4. 6.]
[-3 -2 -1]
~~~

리스트와 배열 연산의 의미 자체가 다르다. NumPy의 .은 0이 생략된 실수 표시이며, 정확한 공백 폭은 환경에 따라 변할 수 있다.

### 5. 파이 차트

네 개의 값을 빨강, 파랑, 초록, 분홍으로 표시하고 두 번째 조각만 0.1만큼 분리하며 소수 첫째 자리까지 퍼센트로 표시하려면?

~~~python
plt.pie([10, 20, 30, 40],
        colors=["red", "blue", "green", "pink"],
        labels=["A", "B", "C", "D"],
        autopct="%.1f%%",
        explode=(0, 0.1, 0, 0),
        startangle=90)
~~~

파라미터의 s와 =, 리스트 길이, 퍼센트 포맷을 확인한다.

## 학습 회고

- 문제: 처음에는 출력 모양과 데이터 자체를 혼동하기 쉬웠다. 특히 공백, 따옴표, 개행 및 실수 표기에서 실수가 발생할 수 있었다.
- 접근: 함수가 반환하는 자료형, 입력과 결과, 원소별 처리 여부를 구분하고 실제로 실행해 비교한다.
- 다음 단계: CSV를 읽는 것에서 더 나아가 결측치와 인코딩을 체계적으로 처리하고, 여러 데이터셋의 요약 통계와 시각화를 비교하는 독립적인 분석 프로젝트로 발전시킨다.

이 기록은 핵심 개념과 직접 재현할 수 있는 사례에 초점을 둔 공개 복습 자료이다. 실습용 숫자는 가상 데이터이며 실제 관측값 또는 공식 통계로 해석하면 안 된다.
