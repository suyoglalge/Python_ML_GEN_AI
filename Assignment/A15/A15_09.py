from functools import reduce

def Product(ino1 , ino2):
    return ino1*ino2

def main():

    Arr = []

    ivalue = int(input("Enter how many element u want :"))

    for i in range( 0 , ivalue ,1):

        ino = int(input("Enter the number :"))
        Arr.append(ino)

    final = reduce(Product,Arr)

    print(final)

if __name__ =="__main__":
    main()