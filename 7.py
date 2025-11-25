N = int(input())
category_total = {}
# 讀取每筆消費資料
for _ in range(N):
    cat, item, price = input().split()
    price = int(price)   
    # 累加類別總金額
    if cat not in category_total:
        category_total[cat] = 0
    category_total[cat] += price
# 找花最多錢的類別（如金額相同，依字母順序自動由 max 決定）
highest_category = max(category_total, key=lambda c: category_total[c])
highest_total = category_total[highest_category]
#max 函式會回傳花費最高的類別名稱
print(f"Highest: {highest_category} ({highest_total})")
# 依類別名稱字母排序輸出
for cat in sorted(category_total.keys()):
    print(f"{cat}: {category_total[cat]}")
