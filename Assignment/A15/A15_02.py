Even = lambda ino:(ino%2==0)

def main():

    Arr = []

    ivalue = int(input("Enter how many element u want :"))

    for i in range( 0 , ivalue ,1):

        ino = int(input("Enter the number :"))
        Arr.append(ino)

    result = list(filter(Even , Arr))

    print(result)
    

if __name__ =="__main__":
    main()