import csv
from collections import defaultdict

# CSVファイル名
FILENAME = "課題2.csv"

def main():
    # 参加者ごとのスコアを格納する辞書
    scores_by_name = defaultdict(list)

    # CSVファイルを読み込む
    with open(FILENAME, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row["名前"]
            score = float(row["スコア"])
            scores_by_name[name].append(score)

    # 各参加者ごとに平均・最高点・最低点を計算して表示
    for name, scores in scores_by_name.items():
        average = sum(scores) / len(scores)
        highest = max(scores)
        lowest = min(scores)
        print(f"{name}: 平均={average:.1f}, 最高点={highest:.0f}, 最低点={lowest:.0f}")


if __name__ == "__main__":
    main()
