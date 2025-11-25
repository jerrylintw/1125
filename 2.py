goal = int(input())
steps = list(map(int, input().split()))

total = sum(steps)

print(f"Total: {total}")
if total >= goal:
    print("Goal Achieved!")
else:
    print("Keep Walking!")
