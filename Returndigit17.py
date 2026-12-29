def Count(No):
    Cnt = 0

    while No > 0:
        No = No // 10
        Cnt = Cnt + 1

    return Cnt

def main():
    No = int(input("Enter a number: "))

    Ans = Count(No)

    print("Number of digits =", Ans)

if __name__ == "__main__":
    main()