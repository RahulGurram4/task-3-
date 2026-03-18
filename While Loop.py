# Section 2: While Loop (11–15)

i = 0
while i <= 20:
    print(i)
    i += 1

num = int(input("Enter number for factorial: "))
fact = 1
counter = 1
while counter <= num:
    fact *= counter
    counter += 1
print(fact)

number = 1234
reverse = 0
while number:
    digit = number % 10
    reverse = digit + reverse * 10
    number //= 10
print(reverse)

num = 896
digit_count = 0
while num:
    digit_count += 1
    num //= 10
print(digit_count)

while True:
    text = input("Enter something: ")
    if text == "stop":
        break
print("User entered 'stop', loop exited")