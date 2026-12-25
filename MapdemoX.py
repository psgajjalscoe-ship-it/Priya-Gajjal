Checkeven = lambda No: No % 2 == 0
increment = lambda No: No + 1
def main():
    Data = [1,2,3,4,5,6]

    print("input data:", Data)
    FData = list(filter(Checkeven, Data))
    print("Data after filter:",FData)
    MData = list(map(increment, FData))
    print("Data after map:",MData)


if __name__ == "__main__":
    main()