---
title: "[데이터분석기초 5강] 파일 입출력과 CSV"
date: 2026-12-23 09:04:00 +0900
description: "read 계열, 파일 모드, 문자열 정제, CSV 저장을 실습"
categories: ["학습기록", "데이터분석기초"]
tags: ["Python", "데이터분석"]
comments: false
---

[전체 강의 목차 및 기말 복습](/posts/data-analysis-review/)

## 1. 파일 열기와 닫기

파일은 프로그램이 종료돼도 데이터를 보관할 수 있는 저장 공간이다. open(경로, 모드)로 파일 객체를 얻는다. 읽기와 쓰기가 끝나면 close()로 운영체제 자원을 반환하고 쓰기 버퍼의 데이터도 반영되게 한다. 읽기 모드라도 자원 반환은 필요하다. with 블록을 벗어나면 예외가 발생해도 자동으로 닫힌다.

| 모드 | 의미 |
|---|---|
| r (기본값) | 텍스트 읽기, 파일이 없으면 오류 |
| w | 텍스트 쓰기, 기존 파일은 열 때 내용 삭제, 없으면 생성 |
| a | 텍스트 이어 쓰기, 없으면 생성 |
| rb | 이진 읽기 |
| wb | 이진 쓰기 |
| ab | 이진 이어 쓰기 |

~~~python
with open("sample.txt", "w", encoding="utf-8") as f:
    f.write("사과\n바나나\n포도\n")
~~~

## 2. read, readline, readlines

각 예제는 아래와 같은 파일을 사용한다. 마지막 줄에도 개행이 있다고 가정한다.

~~~text
사과
바나나
포도
~~~

~~~python
with open("sample.txt", encoding="utf-8") as f:
    print(repr(f.read()))
with open("sample.txt", encoding="utf-8") as f:
    print(repr(f.readline()))
    print(f.readlines())
~~~

~~~text
'사과\n바나나\n포도\n'
'사과\n'
['바나나\n', '포도\n']
~~~

| 함수 | 반환형 | 읽는 범위 |
|---|---|---|
| read() | str | 현재 위치부터 파일 끝까지 |
| read(n) | str | 최대 n개 문자(이진 모드는 바이트) |
| readline() | str | 현재 위치부터 한 줄 |
| readlines() | list[str] | 남은 모든 줄을 원소로 저장 |

파일 읽기는 위치를 이동시킨다. 따라서 readline() 뒤의 readlines()에는 이미 읽은 첫 줄이 포함되지 않는다. 파일 끝의 readline()/read()는 빈 문자열, readlines()는 빈 리스트를 반환한다. 마지막 줄에 실제 개행이 없는 파일이라면 자동으로 붙이지 않는다. seek(0)은 파일 시작 위치로 돌린다.

~~~python
with open("sample.txt", encoding="utf-8") as f:
    for line in f:
        print(line, end="")
~~~

~~~text
사과
바나나
포도
~~~

end=""는 공백 붙이기가 아니라 print의 출력 끝에 아무것도 추가하지 않는 옵션이다. 파일에서 읽은 line 자체가 개행을 가진다면 print의 기본 개행까지 더할 경우 빈 줄이 추가된다. 반면 print(f.readlines())는 리스트 표현을 한 번 출력하므로 각 원소의 줄바꿈은 \n이라고 보인다. 문자열에 들어 있는 줄바꿈 문자는 문자열 자체를 print할 때 실제 줄바꿈이 된다. repr()은 이스케이프 표현을 확인하는 도구다.

## 3. 파일 쓰기와 이진 파일 복사

write()는 문자열을 쓰고 자동 개행하지 않는다. writelines()는 문자열들을 이어서 쓰며 자동 개행하지 않는다.

~~~python
with open("output.txt", "w", encoding="utf-8") as f:
    f.writelines(["첫째\n", "둘째\n"])
with open("output.txt", "a", encoding="utf-8") as f:
    f.write("셋째\n")
~~~

이미지, 음성, 실행 파일 등은 대개 문자 인코딩을 해석하지 않고 바이트 그대로 다룬다.

~~~python
with open("input.png", "rb") as src, open("copy.png", "wb") as dst:
    while True:
        chunk = src.read(8192)
        if not chunk:
            break
        dst.write(chunk)
~~~

read(1)로 한 바이트씩 복사할 수도 있지만 실제 파일은 묶어서 읽으면 효율적이다. 이진 파일 끝에서는 b''가 반환된다. 원본과 대상은 다른 경로를 사용해야 한다. 대상 wb는 기존 내용을 지운다.

## 4. 문자열 정제: strip, split, join, map

~~~python
print("  서울, 부산\n".strip())
print("서울, 부산".split(","))
print("서울, 부산".split(", "))
print("2026-08-03".split("-"))
print("A:B:C".split(":"))
print(":".join(["서울", "부산"]))
print("--".join("ABC"))
print(",".join(map(str, [10, 20, 30])))
~~~

~~~text
서울, 부산
['서울', ' 부산']
['서울', '부산']
['2026', '08', '03']
['A', 'B', 'C']
서울:부산
A--B--C
10,20,30
~~~

split은 문자열을 기준에 따라 나누어 리스트를 반환한다. 리스트에 split을 호출할 수 없다. 구분자 생략 시 연속된 공백을 구분자로 처리한다. join은 문자열 원소 사이에 구분자를 넣어 하나의 문자열로 반환한다. 모든 원소가 문자열이어야 하므로 숫자가 섞이면 map(str, ...)이 필요하다. 이미 문자열인 리스트에는 map(str, ...)이 필수는 아니다.

## 5. CSV 파일 읽고 쓰기

CSV는 행과 열을 텍스트로 저장하는 형식이다. 쉼표를 포함한 값은 따옴표 등 CSV 형식 규칙으로 처리한다. 단순 split(',')보다 csv 모듈이 적합하다.

~~~python
import csv

with open("students.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["이름", "키"])
    writer.writerows([["민수", 172], ["수진", 160], ["지민", 166]])

with open("students.csv", "r", encoding="utf-8", newline="") as f:
    data = csv.reader(f)
    header = next(data)
    print(header)
    for row in data:
        if int(row[1]) >= 165:
            print(row[0], row[1])
~~~

파일의 내용:

~~~text
이름,키
민수,172
수진,160
지민,166
~~~

출력:

~~~text
['이름', '키']
민수 172
지민 166
~~~

csv.reader(f)는 한 행씩 문자열 리스트를 반환하는 반복자를 만든다. next(data)는 다음 행을 하나 소비하며, 첫 행이 헤더라면 헤더를 건너뛰거나 저장할 수 있다. csv.writer(f)는 작성 객체를 만들고 writerow(row)는 한 행, writerows(rows)는 여러 행을 쓴다. 기존 파일을 유지할지는 writerow가 아닌 open의 모드가 결정한다. newline=""은 CSV 모듈이 줄바꿈 처리를 담당하게 하는 옵션이며, 쉼표 뒤 공백 제거와 무관하다.

## 6. 연습: 행을 변환해서 다른 CSV로 저장

~~~python
import csv

with open("students.csv", encoding="utf-8", newline="") as src, \
        open("students_m.csv", "w", encoding="utf-8", newline="") as dst:
    reader = csv.reader(src)
    writer = csv.writer(dst)
    next(reader)
    writer.writerow(["이름", "키(m)"])
    for row in reader:
        if len(row) < 2 or not row[1].strip():
            continue
        meters = float(row[1]) / 100
        writer.writerow([row[0], f"{meters:.2f}"])
~~~

~~~text
이름,키(m)
민수,1.72
수진,1.60
지민,1.66
~~~

핵심 흐름은 open → reader → next → 반복 → 값 검사 → 변환 → writerow이다. 원본 CSV의 헤더와 실제 데이터 열에 맞춰 인덱스를 지정한다.

