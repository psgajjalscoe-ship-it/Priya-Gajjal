def Count(n):
    c = 0

    while n > 0:
        n = n // 10
        c = c + 1

    print("Total digits =", c)

num = int(input("Enter number: "))
Count(num)