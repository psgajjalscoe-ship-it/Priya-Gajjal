def Prime(n):
    c = 0

    for i in [1,2,3,4,5,6,7,8,9,10,11]:
        if i <= n:
            if n % i == 0:
                c = c + 1

    if c == 2:
        print("Prime Number")
    else:
        print("Not Prime")

num = int(input("Enter number: "))
Prime(num)