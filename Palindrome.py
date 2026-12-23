def Palindrome(n):
    temp = n
    r = 0

    while n > 0:
        d = n % 10
        r = r * 10 + d
        n = n // 10

    if temp == r:
        print("Palindrome")
    else:
        print("Not Palindrome")

num = int(input("Enter number: "))
Palindrome(num)