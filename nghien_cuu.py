"""Nghiên cứu Timsort và tính ổn định của Python."""
import random
import timeit

random.seed(30)
n = 200000
random_values = [random.randint(0, n) for _ in range(n)]
sorted_values = list(range(n))
reverse_values = list(range(n - 1, -1, -1))
almost_sorted = sorted_values[:]
for _ in range(n // 100):
    i = random.randrange(n)
    j = random.randrange(n)
    almost_sorted[i], almost_sorted[j] = almost_sorted[j], almost_sorted[i]

datasets = [
    ("Ngẫu nhiên", random_values),
    ("Đã xếp", sorted_values),
    ("Xếp ngược", reverse_values),
    ("Đã xếp, đảo 1%", almost_sorted),
]

for name, values in datasets:
    elapsed = timeit.timeit(lambda: sorted(values), number=1) * 1000
    print(f"{name}: {elapsed:.3f} ms")

players = [["A", 100], ["B", 100], ["C", 90], ["D", 100]]
ranked = sorted(players, key=lambda player: -player[1])
print("Ví dụ ổn định:", ranked)
