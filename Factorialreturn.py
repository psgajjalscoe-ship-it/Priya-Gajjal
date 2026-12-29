def Factorial(No):
    Fact = 1

    for i in range(1, No + 1):
        Fact = Fact * i

    return Fact

def main():
    No = int(input("Enter a number: "))

    Ans = Factorial(No)

    print("Factorial =", Ans)

if __name__ == "__main__":
    main()