---
title: "[데이터분석기초 1강] 파이썬 시작하기"
date: 2026-12-23 09:00:00 +0900
description: "프로그래밍 언어, 실행 환경, 라이브러리의 차이"
categories: ["학습기록", "데이터분석기초"]
tags: ["Python", "데이터분석"]
comments: false
---

[전체 강의 목차 및 기말 복습](/posts/data-analysis-review/)

## 1. 파이썬의 역할

프로그래밍은 입력을 받고, 규칙에 따라 처리하고, 결과를 내도록 컴퓨터에 지시하는 일이다. 기계어는 컴퓨터가 실행할 수 있는 명령이며, 고급 언어는 사람이 이해하기 쉬운 표현을 제공한다. Python은 가독성이 높은 범용 언어로 데이터 처리, 자동화, AI 등에 활용된다. 일반적인 CPython 구현은 소스 코드를 바이트코드로 컴파일한 뒤 가상 머신에서 실행한다.

- 대화형 환경(REPL): 한 명령씩 시험하고 결과를 바로 확인한다.
- 스크립트: 코드를 .py 파일로 저장하고 반복 실행한다.
- Jupyter Notebook: 코드, 설명, 실행 결과를 셀 단위로 기록한다. 셀의 실행 순서 및 기존 변수 상태에 주의한다.
- 들여쓰기: 코드 블록의 범위를 결정한다. 보통 공백 4칸을 사용한다.
- 주석: # 뒤의 설명은 실행되지 않는다.

~~~python
# 첫 실습
print("Hello, Python!")
print(3 + 5)
~~~

~~~text
Hello, Python!
8
~~~

## 2. 실행 환경과 모듈

터미널에서 python --version으로 버전을 확인하고 python example.py로 파일을 실행한다. 환경에 따라 python3 명령을 쓴다.

| 구분 | 예시 | 사용 방법 |
|---|---|---|
| 내장 함수 | print, len, int, float, range, open | 별도 import 불필요 |
| 표준 라이브러리 | csv, random, math, pathlib | import 후 사용 |
| 외부 라이브러리 | numpy, matplotlib | 환경에 설치 후 import |

~~~bash
python -m pip install numpy matplotlib
~~~

~~~python
import math
print(math.sqrt(25))
~~~

결과: 5.0. 모듈은 기능을 모아 놓은 코드 단위이고, import는 그 모듈을 사용할 수 있게 한다. import numpy as np는 NumPy를 np라는 짧은 이름으로 접근하게 하는 문법이다.

## 3. 학습할 때 확인할 사항

- 변수 이름은 숫자로 시작할 수 없고 대소문자가 구분된다.
- 문자열은 따옴표로 감싸며 식과 구분된다.
- 코드 블록을 구분하는 들여쓰기는 의미가 있다.
- SyntaxError는 문법, NameError는 정의하지 않은 이름, TypeError는 자료형에 맞지 않는 연산을 먼저 확인한다.
- 오류가 발생하면 오류 메시지의 마지막 줄, 발생 위치, 입력값, 자료형 순서로 확인한다.

이후에는 계산기, 조건·반복문, 자료구조, 파일과 CSV, 공공데이터, 시각화, NumPy 순서로 분석 도구를 확장한다.

