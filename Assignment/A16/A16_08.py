def Display(ino):

    for i in range(ino):
        print("*","",end="")



def main():

    ivalue = int(input("Enter the number:"))
    Display(ivalue)

    


if __name__=="__main__":
    main()