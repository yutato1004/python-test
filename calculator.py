num1 = float(input("1つ目の数値を入力してください: "))
op = input("演算子を入力してください（+ - * /）: ")
num2 = float(input("2つ目の数値を入力してください: "))

if op == "+":
    result = num1 + num2
elif op == "-":
    result = num1 - num2
elif op == "*":
    result = num1 * num2
elif op == "/":
    if num2 == 0:
        print("エラー: 0で割ることはできません")
        exit()
    result = num1 / num2
else:
    print("エラー: 無効な演算子です")
    exit()

print(f"結果: {result}")
