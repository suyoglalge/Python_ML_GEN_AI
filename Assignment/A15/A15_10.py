def Counting(ino):
    count=0
    if(ino%2==0):
        count=count+1
    return count

def main():

    Arr = []

    ivalue = int(input("Enter how many element u want :"))

    for i in range( 0 , ivalue ,1):

        ino = int(input("Enter the number :"))
        Arr.append(ino)

    final =(len(list(filter(Counting,Arr))))

    print(final)

if __name__ =="__main__":
    main()