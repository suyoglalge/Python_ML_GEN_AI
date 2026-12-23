Length = lambda ino:len(ino)>5

def main():

    Arr = []

    ivalue = int(input("Enter how many element u want :"))

    for i in range( 0 , ivalue ,1):

        ino = (input("Enter the number :"))
        Arr.append(ino)

    final = list(filter(Length,Arr))

    print(final)

if __name__ =="__main__":
    main()