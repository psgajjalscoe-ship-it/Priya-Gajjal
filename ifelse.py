def ChkNum(No):
    if No % 5 == 0:
        return True
    else:
        return False

def main():
    No = int(input("Enter a number: "))

    Ans = ChkNum(No)

    print(Ans)

if __name__ == "__main__":
    main()