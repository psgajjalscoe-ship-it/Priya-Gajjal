import Arithmetic

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))

    Ans = Arithmetic.Add(No1, No2)
    print("Addition =", Ans)

    Ans = Arithmetic.Sub(No1, No2)
    print("Subtraction =", Ans)

    Ans = Arithmetic.Mult(No1, No2)
    print("Multiplication =", Ans)

    Ans = Arithmetic.Div(No1, No2)
    print("Division =", Ans)

if __name__ == "__main__":
    main()