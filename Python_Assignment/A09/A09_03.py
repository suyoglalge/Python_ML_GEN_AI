def Square(ino):

    result =0

    result = ino*ino

    return result

def main():

    number=0
    result=0

    number = int(input("Enter the number :"))

    result = Square(number)

    print("The Square of numbe is :",result)


if __name__=="__main__":
    main()