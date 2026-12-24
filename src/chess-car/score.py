score = {
    "帅": 10,
    "车": 5,
    "马": 3,
    "炮": 3,
    "相": 2,
    "仕": 2,
    "兵": 1
}

def calculate_score(names):
    total_score = 0
    for name in names:
        if name not in score:
            print(f"跳过未知棋子: {name}")
            continue
        total_score += score[name]
    return total_score

if __name__ == "__main__":
    names = input("请输入棋子名称（用空格分隔）: ").split()
    print(f"总分: {calculate_score(names)}")