number = int(input("Enter a number: "))

number = abs(number)

digit_count = 0
temp = number

while temp > 0:
    digit_count += 1
    temp = temp // 10

print(f"The number of digits is: {digit_count}")
