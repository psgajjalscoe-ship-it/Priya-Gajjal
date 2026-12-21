def Chkdivisible(n):
    if n % 3 == 0 and n % 5 == 0:
        print("divisible by 3 and 5")
    else:
        print("Not divisible by 3 and 5")

num = int(input("Enter the number:",))

Chkdivisible(num)