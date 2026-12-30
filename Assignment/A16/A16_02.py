def CheckNum(ino):

    if(ino%2==0):
        print("Number is Even")

    else:
        print("Number is Odd:")

    
def main():

    ivalue = int(input("Enter the number:"))

    CheckNum(ivalue)


if __name__=="__main__":
    main()