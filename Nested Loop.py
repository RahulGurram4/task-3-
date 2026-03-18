# Section 3: Nested Loop (16–20)

for i in range(1, 5):
    for j in range(i):
        print(j + 1, end='')
    print()

for i in range(1, 6):
    for j in range(1, 11):
        print(f'{i} x {j} = {i * j}')
        if j == 10:
            print()

size = 3
current = 1
for i in range(size):
    for j in range(size):
        print(current, end=' ')
        current += 1
    print()