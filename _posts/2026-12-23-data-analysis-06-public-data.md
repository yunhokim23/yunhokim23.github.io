---
title: "[데이터분석기초 6강] 공공데이터 수집과 기온 분석"
date: 2026-12-23 09:05:00 +0900
description: "CSV 헤더, 결측치, 최대값, 날짜 분리"
categories: ["학습기록", "데이터분석기초"]
tags: ["Python", "데이터분석"]
comments: false
---

[전체 강의 목차 및 기말 복습](/posts/data-analysis-review/)

## 1. 공공데이터 분석의 흐름

공공기관에서 제공하는 데이터는 CSV나 다른 형식으로 내려받을 수 있다. 분석에는 데이터 출처, 날짜 범위, 관측 지역, 단위, 결측값의 정의, 파일 인코딩 확인이 필요하다. 예를 들어 기상자료개방포털에서는 기상 관측 자료를, 공공데이터포털에서는 분야별 공공자료를 찾을 수 있다.

이 글은 외부 데이터가 없어도 재현할 수 있도록 아래의 가상 기온 데이터를 사용한다. 실제 관측값이 아니다.

~~~csv
날짜,지점,평균기온,최저기온,최고기온
2026-01-02,108,-2.4,-6.0,2.5
2026-08-03,108,29.1,25.6,35.2
2026-08-04,108,30.0,26.0,36.5
2026-08-05,108,29.0,25.0,
~~~

## 2. 헤더와 숫자 변환

~~~python
import csv

with open("weather.csv", encoding="utf-8", newline="") as f:
    data = csv.reader(f)
    header = next(data)
    print(header)
    for row in data:
        if row[-1].strip() == "":
            continue
        row[-1] = float(row[-1])
        print(row)
~~~

~~~text
['날짜', '지점', '평균기온', '최저기온', '최고기온']
['2026-01-02', '108', '-2.4', '-6.0', 2.5]
['2026-08-03', '108', '29.1', '25.6', 35.2]
['2026-08-04', '108', '30.0', '26.0', 36.5]
~~~

reader가 읽어 온 값은 기본적으로 문자열이다. 최고기온만 float으로 변환했기 때문에 지점, 평균기온, 최저기온은 따옴표가 있는 문자열로 남는다. 22.0과 22는 수치가 같아도 float과 int로 표현이 다르다.

## 3. 최고기온과 날짜 찾기

~~~python
import csv

max_temp = None
max_date = None
with open("weather.csv", encoding="utf-8", newline="") as f:
    data = csv.reader(f)
    next(data)
    for row in data:
        if len(row) < 5 or row[-1].strip() == "":
            continue
        temp = float(row[-1])
        if max_temp is None or temp > max_temp:
            max_temp = temp
            max_date = row[0]

if max_temp is not None:
    print(max_date, max_temp)
~~~

~~~text
2026-08-04 36.5
~~~

초기값을 None으로 두면 모든 기온이 음수인 경우에도 정확히 첫 값을 채택한다. >=를 쓰면 동률일 때 나중 값, >를 쓰면 최초 값이 유지된다. 데이터가 없는 조건도 따로 확인한다.

## 4. 날짜를 연·월·일로 나누기

~~~python
date = "2026-08-03"
parts = date.split("-")
print(parts)
print(parts[0], parts[1], parts[2])
print(int(parts[1]))
print(int(parts[1]) - 1)
~~~

~~~text
['2026', '08', '03']
2026 08 03
8
7
~~~

row[0]은 날짜 문자열, row[0].split('-')[1]은 월 문자열, int(...)는 월 정수, int(...)-1은 12개 월별 리스트의 0부터 시작하는 인덱스이다. 일자를 얻으려면 [2]를 사용한다. CSV에 날짜 형식이 다르면 그 형식에 맞춰 처리하거나 datetime을 이용한다.

## 5. 실전에서 점검할 사항

- 인코딩이 UTF-8이 아닐 수 있으므로 원본 설명을 확인한다. UTF-8 BOM이 있으면 utf-8-sig가 유용하다.
- 결측값은 빈 문자열 외에도 NA, 특수 기호 등으로 표시될 수 있다. 숫자 변환 전 확인한다.
- 문자열 비교와 숫자 비교는 다르다. 예를 들어 '9' > '10'은 True지만 9 > 10은 False다.
- 날짜별 데이터를 월 그룹에 저장하면 같은 월에 여러 관측값이 남는다. 일별 값을 모두 유지하는 것이 분포 분석의 목적이며, 월 평균이 필요할 때는 별도 집계한다.

