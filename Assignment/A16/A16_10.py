def Count(name):

    return(len(name))



def main():

    value = input("Enter the name")
    iret = Count(value)

    print("Length of name is :",iret)

if __name__=="__main__":
    main()