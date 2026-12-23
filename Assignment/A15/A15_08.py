Divisible = lambda ino:((ino%3==0)and(ino%5==0))
        

def main():

    Arr = []

    ivalue = int(input("Enter how many element u want :"))

    for i in range( 0 , ivalue ,1):

        ino = int(input("Enter the number :"))
        Arr.append(ino)

    final = list(filter(Divisible,Arr))

    print(final)

if __name__ =="__main__":
    main()