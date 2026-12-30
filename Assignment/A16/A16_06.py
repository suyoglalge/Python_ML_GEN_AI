def CheckNum(ino):

    if(ino>0):
        print("Number is Positive")

    else:
        print("Number is Negative")

    
def main():

    ivalue = int(input("Enter the number:"))

    CheckNum(ivalue)


if __name__=="__main__":
    main()