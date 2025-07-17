import random

# 2桁の数字を50個ランダムに生成
numbers = []
for i in range(50):
    # 2桁の数字（10-99）をランダムに生成
    random_number = random.randint(10, 99)
    numbers.append(random_number)

# 生成された数字を表示
print("生成された2桁の数字（50個）:")
print(numbers)

# 大きい順（降順）に並び替え
sorted_numbers = sorted(numbers, reverse=True)

# 並び替え後の数字を表示
print("\n大きい順に並び替えた結果:")
print(sorted_numbers)

# より見やすく表示（10個ずつ改行）
print("\n見やすく表示（10個ずつ改行）:")
for i in range(0, len(sorted_numbers), 10):
    print(sorted_numbers[i:i+10]) 