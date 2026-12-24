def Display(grades):

    if((grades<100)and(grades>=75)):
        print("Distinction")
    elif((grades<75)and(grades>=60)):
        print("First Class")
    elif((grades<60)and(grades>50)):
        print("Second Class")
    else:
        print("fail")

def main():
    ino = float(input("Enter your grades: "))

    Display(ino)


if __name__ == "__main__":
    main()