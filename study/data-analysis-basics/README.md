# 데이터분석기초 — 재현 실습

1~9강(파이 차트까지)의 복습 기록과 연결되는 실행 코드다. 예제의 날짜와 수치는 가상 데이터이며 실제 공공 관측치가 아니다.

## 실행

~~~bash
python -m pip install numpy matplotlib
python study/data-analysis-basics/examples.py
~~~

실행한 디렉터리의 data-analysis-output 폴더에 sample.txt, weather.csv, 그래프 PNG 5개를 생성한다. 화면 표시가 필요 없는 환경에서도 작동하도록 Agg 백엔드를 사용한다. 같은 이름의 실습 출력 파일은 다시 실행할 때 덮어쓴다.

검증 항목: readline 이후 남은 readlines, 최고기온, 월 분류, 배열 마스크, 비복원 추출. 그래프: 꺾은선, 히스토그램, 상자그림, 인구 피라미드, 파이 차트.

[학습 기록 전체 목차](https://yunhokim23.github.io/posts/data-analysis-review/)
