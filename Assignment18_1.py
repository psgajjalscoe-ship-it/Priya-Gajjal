def SumList(Data):
    Sum = 0

    for i in Data:
        Sum = Sum + i

    return Sum

def main():
    Data = []

    No = int(input("Enter number of elements: "))

    for i in range(No):
        Value = int(input("Enter element: "))
        Data.append(Value)

    print("Input List:", Data)

    Ans = SumList(Data)

    print("Addition =", Ans)

if __name__ == "__main__":
    main()