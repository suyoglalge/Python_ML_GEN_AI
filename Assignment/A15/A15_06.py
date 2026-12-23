from functools import reduce

def mini(ino1 , ino2):

    if (ino1>ino2):
        return ino2
    else:
        return ino1



def main():

    Arr = []

    ivalue = int(input("Enter how many element u want :"))

    for i in range( 0 , ivalue ,1):

        ino = int(input("Enter the number :"))
        Arr.append(ino)

    final = reduce(mini,Arr)

    print(final)

if __name__ =="__main__":
    main()