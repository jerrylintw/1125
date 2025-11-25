import math
# 定義計算每人應付金額的函數
def calculate_share(amount, people):
    # 加上 10% 服務費後，無條件捨去至整數
    total = int(amount * 1.1)

    # 每人應付 = 總額 / 人數，然後無條件進位
    per_person = math.ceil(total / people)
#ceil是向上取整函數 簡單來說就是不管小數點後面是什麼數字 
#都會進位到下一個整數
    return total, per_person


# 讀取輸入
amount, people = map(int, input().split())
# 計算結果
total, per_person = calculate_share(amount, people)
# 輸出結果
print(f"Total: {total}, Per person: {per_person}")
