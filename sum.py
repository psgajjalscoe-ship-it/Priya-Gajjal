def Sum(n):
    s = 0
    for i in range(1,10):
        s = s + i
    print("Sum =", s)

num = int(input("Enter a number: "))
Sum(num)