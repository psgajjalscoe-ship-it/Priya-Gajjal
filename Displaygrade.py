def Grade(m):
    if m >= 75:
        print("Distinction")
    elif m >= 60:
        print("First Class")
    elif m >= 50:
        print("Second Class")
    else:
        print("Fail")

marks = int(input("Enter marks: "))
Grade(marks)