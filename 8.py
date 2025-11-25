N, K = map(int, input().split())

players = list(range(1, N + 1))
index = 0

while len(players) > 1:
    index = (index + K - 1) % len(players)
    players.pop(index)

print(f"Winner is {players[0]}")

