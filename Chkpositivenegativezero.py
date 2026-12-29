def Chk(No):
    
    if No > 0:
        print("Positive Number")

    elif No < 0:
        print("Negative Number")

    else:
        print("Zero")

def main():
    No = int(input("Enter a number: "))
    Chk(No)

if __name__ == "__main__":
    main()