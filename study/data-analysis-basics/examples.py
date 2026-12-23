"""데이터분석기초 종합 재현 실습. 모든 수치 데이터는 가상 예시다."""
import csv
from pathlib import Path
import random

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

def main():
    output = Path("data-analysis-output")
    output.mkdir(exist_ok=True)
    text_path = output / "sample.txt"
    text_path.write_text("사과\n바나나\n포도\n", encoding="utf-8")
    with text_path.open(encoding="utf-8") as f:
        assert f.readline() == "사과\n"
        assert f.readlines() == ["바나나\n", "포도\n"]

    weather = output / "weather.csv"
    rows = [
        ["날짜", "지점", "평균기온", "최저기온", "최고기온"],
        ["2026-01-02", "108", "-2.4", "-6.0", "2.5"],
        ["2026-08-03", "108", "29.1", "25.6", "35.2"],
        ["2026-08-04", "108", "30.0", "26.0", "36.5"],
        ["2026-08-05", "108", "29.0", "25.0", ""],
    ]
    with weather.open("w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(rows)

    months = [[] for _ in range(12)]
    dates, highs = [], []
    with weather.open(encoding="utf-8", newline="") as f:
        data = csv.reader(f)
        next(data)
        for row in data:
            if len(row) < 5 or not row[-1].strip():
                continue
            temp = float(row[-1])
            dates.append(row[0])
            highs.append(temp)
            month = int(row[0].split("-")[1])
            months[month - 1].append(temp)
    highest = int(np.argmax(highs))
    print("최고기온:", dates[highest], highs[highest])
    assert (dates[highest], highs[highest]) == ("2026-08-04", 36.5)
    assert months[0] == [2.5] and months[7] == [35.2, 36.5]

    fig, ax = plt.subplots()
    ax.plot(dates, highs, "r-o", label="High")
    ax.set_title("Synthetic daily temperature")
    ax.tick_params(axis="x", rotation=30)
    ax.legend()
    fig.tight_layout()
    fig.savefig(output / "temperature.png")
    plt.close(fig)

    rng = random.Random(42)
    dice = [rng.randint(1, 6) for _ in range(1000)]
    fig, ax = plt.subplots()
    ax.hist(dice, bins=np.arange(0.5, 7.0, 1), rwidth=0.9)
    ax.set_xticks(range(1, 7))
    ax.set_title("Dice frequency")
    fig.savefig(output / "histogram.png")
    plt.close(fig)

    fig, ax = plt.subplots()
    ax.boxplot([months[0], months[7]], showfliers=False)
    ax.set_xticks([1, 2], ["January", "August"])
    ax.set_title("Synthetic temperature distribution")
    fig.savefig(output / "boxplot.png")
    plt.close(fig)

    a = np.arange(-5, 5)
    print("절댓값 3 초과:", a[abs(a) > 3])
    assert (a[abs(a) > 3] == np.array([-5, -4, 4])).all()
    picks = np.random.default_rng(42).choice(10, 6, replace=False)
    assert len(set(picks)) == 6
    print("중복 없는 난수:", picks)

    male = np.array([45, 55, 60])
    female = np.array([50, 52, 58])
    ages = np.arange(len(male))
    fig, ax = plt.subplots()
    ax.barh(ages, -male, label="Male")
    ax.barh(ages, female, label="Female")
    ax.set_yticks(ages)
    ax.axvline(0, color="k")
    ax.legend()
    fig.savefig(output / "population.png")
    plt.close(fig)

    fig, ax = plt.subplots()
    ax.pie([male.sum(), female.sum()], labels=["Male", "Female"],
           colors=["crimson", "darkcyan"], autopct="%.1f%%",
           explode=(0, 0.1), startangle=90)
    ax.legend()
    ax.set_aspect("equal")
    fig.savefig(output / "pie.png")
    plt.close(fig)
    print("실습 검증 완료. 결과:", output.resolve())

if __name__ == "__main__":
    main()
