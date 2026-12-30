def CheckNum(ino):

    if(ino%5==0):
        return True

    else:
        return False

    
def main():

    ivalue = int(input("Enter the number:"))

    iret = CheckNum(ivalue)

    if(iret):
        print("It is Divisible by 5")
    else:
        print("It is not Divisible by 5")


if __name__=="__main__":
    main()