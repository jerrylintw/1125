age, time = map(int, input().split())

# 敬老/兒童票
if age >= 65 or age <= 12:
    price = 140
else:
    # 一般票 280，早場（< 1200）打八折無條件捨去
    if time < 1200:
        price = int(280 * 0.8)  # or price = (280 * 8) // 10
    else:
        price = 280

print(price)
