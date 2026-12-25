from functools import reduce

Maximum = lambda A, B: A if A > B else B
def main():
    Data = [10, 25, 5, 40, 15]

    print("Input data:", Data)


    RData = reduce(Maximum, Data)
    print("Maximum element:", RData)

if __name__ == "__main__":
    main()