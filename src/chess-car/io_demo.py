from pathlib import Path

log = Path(__file__).with_name("test.log")
result = input("输入本次检测结果：")
with log.open("a", encoding="utf-8") as stream:
    stream.write(result + "\n")
print(log.read_text(encoding="utf-8"), end="")
