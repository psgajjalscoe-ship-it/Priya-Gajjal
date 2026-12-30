def Minimum(Data):
    Min = Data[0]

    for i in Data:
        if i < Min:
            Min = i

    return Min

def main():
    Data = []

    No = int(input("Enter number of elements: "))

    for i in range(No):
        Value = int(input("Enter element: "))
        Data.append(Value)

    print("Input List:", Data)

    Ans = Minimum(Data)

    print("Minimum number =", Ans)

if __name__ == "__main__":
    main()