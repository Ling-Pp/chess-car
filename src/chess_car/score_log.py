from pathlib import Path

from score import calculate_score

LOG_PATH = Path(__file__).with_name("scores.log")

names = input("输入棋子：").split()
total = calculate_score(names)
with open(LOG_PATH, "a", encoding="utf-8") as stream:
    stream.write(f"{' '.join(names)} => {total}\n")
print(total)
