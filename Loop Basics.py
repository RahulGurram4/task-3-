# Section 1: Loop Basics (1–10)

for i in range(1, 51):
    print(i)

for i in range(1, 101):
    if i % 2 == 0:
        print(i)

for i in range(1, 101):
    if i % 2 != 0:
        print(i)

for i in range(1, 11):
    print(f'7 x {i} = {7 * i}')

total_sum = 0
for i in range(1, 101):
    total_sum += i
print(total_sum)

for i in range(50, 0, -1):
    print(i)

count_div3 = 0
for i in range(1, 101):
    if i % 3 == 0:
        count_div3 += 1
print(count_div3)

for i in range(1, 11):
    print(i * i)

for i in range(1, 11):
    print(i ** 3)

n = int(input("Enter number: "))
for i in range(n + 1):
    print(i)