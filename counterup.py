try:
    x = 0
    y = int(input("Введи число"))
except ValueError :
    print("Это не число")

while x <= y :
    x = x + 1
    print(x)