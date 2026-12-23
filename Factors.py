def Factors(n):
    i = 1
    while i <= n:
        if n % i == 0:
            print(i)
        i = i + 1

num = int(input("Enter number: "))
Factors(num)