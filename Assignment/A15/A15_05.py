from functools import reduce

Maximum = lambda ino1 , ino :ino1 if ino1>ino else ino


def main():

    Arr = []

    ivalue = int(input("Enter how many element u want :"))

    for i in range( 0 , ivalue ,1):

        ino = int(input("Enter the number :"))
        Arr.append(ino)

    final = reduce(Maximum , Arr)

    print(final)
    
    

if __name__ =="__main__":
    main()