def Maximum(Data):
    Max = Data[0]

    for i in Data:
        if i > Max:
            Max = i

    return Max

def main():
    Data = []

    No = int(input("Enter number of elements: "))

    for i in range(No):
        Value = int(input("Enter element: "))
        Data.append(Value)

    print("Input List:", Data)

    Ans = Maximum(Data)

    print("Maximum number =", Ans)

if __name__ == "__main__":
    main()