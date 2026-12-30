import MarvellousNum
def ChkPrime(No):
    if No <= 1:
        return False

    Count = 0

    for i in range(1, No + 1):
        if No % i == 0:
            Count = Count + 1

    if Count == 2:
        return True
    else:
        return False
def main():
    Data = []

    No = int(input("Enter number of elements: "))

    for i in range(No):
        Value = int(input("Enter element: "))
        Data.append(Value)

    print("Input List:", Data)

    Ans = ListPrime(Data)

    print("Addition of prime numbers =", Ans)

if __name__ == "__main__":
    main()