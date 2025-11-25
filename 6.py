N = int(input())
#下面讀取N個行程的開始與結束時間
events = []
for _ in range(N):
    s, e = map(int, input().split())
    events.append((s, e))

# 依開始時間排序
events.sort(key=lambda x: x[0])

conflict = False
# 檢查行程是否有衝突
for i in range(1, N):
    prev_start, prev_end = events[i-1]
    curr_start, curr_end = events[i]

    # 若新行程的開始 < 前一個行程的結束 → 衝突
    if curr_start < prev_end:
        conflict = True
        break
#用if來判斷是否有衝突並輸出結果
if conflict:
    print("Conflict found")
else:
    print("Schedule OK")
