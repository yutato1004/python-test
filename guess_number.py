import random
import unicodedata

while True:
    answer = random.randint(1, 100)
    count = 0

    print("1～100の数を当ててください。")

    while True:
        guess = int(input("数値を入力してください: "))
        count += 1

        if guess < answer:
            print("もっと大きいです")
        elif guess > answer:
            print("もっと小さいです")
        else:
            print(f"正解！ {count}回目で当たりました")
            break

    again = input("もう一度遊びますか？ (y/n): ")
    again = unicodedata.normalize("NFKC", again).lower()
    if again != "y":
        print("ゲームを終了します")
        break
