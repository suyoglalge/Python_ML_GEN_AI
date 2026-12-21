def Check(ino):

    if((ino%3==0)and(ino%5==0)):
        print("number is divisible by 3 and 15:",ino)

    else:
        print("Number is not divisible by 3 and 15")
def main():

    number = int(input("Enter the number :"))

    Check(number)


if __name__=="__main__":
    main()