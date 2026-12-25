Checklength = lambda S: len(S) > 5
def main():
    Data = ["Python", "C", "Robotics", "Java", "Automation"]

    print("Input data:", Data)

    FData = list(filter(Checklength, Data))
    print("Data after filter:", FData)

if __name__ == "__main__":
    main()