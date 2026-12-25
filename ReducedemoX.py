from functools import reduce
Checkeven = lambda No: No % 2 == 0
increment = lambda No: No + 1
Addition = lambda A, B: A + B
def main():
    Data = [1,2,3,4,5,6]

    print("input data:", Data)
    FData = list(filter(Checkeven, Data))
    print("Data after filter:",FData)
    MData = list(map(increment, FData))
    print("Data after map:",MData)
    RData = reduce(Addition, MData)
    print("Data after reduce:", RData)
if __name__ == "__main__":
    main()