import random

#設定： 回数制限なしにするならNone,回数制限を設定するなら数値を入れる
MAX_ATTEMPTS = 5

def read_int(prompt:str) -> int:
    """
    整数がinputされるまで質問し続ける安全な入力関数
    """
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("整数で入力してね")

def main():
    # 範囲入力
    while True:
        n = read_int("最小値を入力してください")
        m = read_int("最大値を入力してください")
        if n <= m:
            break
        print("エラー：最小値は最大値以下にしてください ")
    
     # 乱数生成
    answer = random.randint(n,m)
     
     # 案内表示
    if MAX_ATTEMPTS is None:
        print(f"{n}~{m}の範囲で当たるまで推理してね")
    else:
        print(f"{n}~{m}の範囲で当たるまで推理してね (最大{MAX_ATTEMPTS}回)")

    # ゲームループ
    attempts = 0
    while True:
        attempts += 1
        guess = read_int(f"{attempts}回目の推理: ")
        
        # 範囲外チェック
        if guess < n or guess > m:
            print("範囲外だよ。設定した範囲内で入力してね")
        elif guess == answer:
            print(f"正解")
            break
        elif guess < answer:
            print("もう少し大きい数字だよ")
        elif guess > answer:
            print("もう少し小さい数字だよ")

        if MAX_ATTEMPTS is not None and attempts >= MAX_ATTEMPTS:
            print(f"残念!正解は{answer}でした")
            break
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("中断しました。")
