def Binary(n):
    b = ""

    while n > 0:
        r = n % 2
        b = str(r) + b
        n = n // 2

    print("Binary =", b)

num = int(input("Enter number: "))
Binary(num)