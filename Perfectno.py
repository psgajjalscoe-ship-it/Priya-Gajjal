def Perfect(n):
    s = 0
    i = 1

    while i < n:
        if n % i == 0:
            s = s + i
        i = i + 1

    if s == n:
        print("Perfect Number")
    else:
        print("Not Perfect Number")

num = int(input("Enter number: "))
Perfect(num)