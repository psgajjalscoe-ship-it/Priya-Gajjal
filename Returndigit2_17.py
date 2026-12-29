def Sum(No):
    S = 0

    while No > 0:
        R = No % 10
        S = S + R
        No = No // 10

    return S

def main():
    No = int(input("Enter a number: "))

    Ans = Sum(No)

    print("Addition of digits =", Ans)

if __name__ == "__main__":
    main()