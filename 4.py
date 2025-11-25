N = int(input())
books = [input() for _ in range(N)]
query = input()
# 將查詢字串轉為小寫
query_lower = query.lower()
matched = []
# 不分大小寫搜尋書名
for title in books:
    if query_lower in title.lower():   # 不分大小寫搜尋
        matched.append(title)
# 輸出結果+if判斷是否有符合的書名
if matched:
    for m in matched:
        print(m)
else:
    print("No match found")