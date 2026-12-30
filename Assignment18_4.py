def Frequency(Data, No):
    Cnt = 0

    for i in Data:
        if i == No:
            Cnt = Cnt + 1

    return Cnt

def main():
    Data = []

    No = int(input("Enter number of elements: "))

    for i in range(No):
        Value = int(input("Enter element: "))
        Data.append(Value)

    Search = int(input("Enter element to search: "))

    Ans = Frequency(Data, Search)

    print("Frequency =", Ans)

if __name__ == "__main__":
    main()