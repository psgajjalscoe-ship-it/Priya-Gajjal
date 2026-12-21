def Factorial(n):
    f = 1
    for i in range(1, 10):
        f = f * i
    print("Factorial =", f)

num = int(input("Enter a number: "))
Factorial(num)