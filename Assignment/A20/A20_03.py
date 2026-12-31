import threading

def EvenList(Array , asize):
    isum=0
    for i in range(0 , asize , 1):
        if(Array[i]%2==0):
             isum = isum+Array[i]

    print(isum)


def OddList(Array,asize):
        isum=0
        for i in range(0 , asize , 1):
            if(Array[i]%2!=0):
                isum = isum+Array[i]
    
        print(isum)


def main():

    ArrayList = []
    ivalue=0

    isize = int(input("Enter number of element you want to insert :"))

    for i in range (0 , isize):
        ivalue = int(input("Enter the number :"))
        ArrayList.append(ivalue)


    EvenThread = threading.Thread(target=EvenList , args=(ArrayList ,isize,))
    OddThread = threading.Thread(target=OddList , args=(ArrayList ,isize,))


    EvenThread.start()
    OddThread.start()

    EvenThread.join()
    OddThread.join()

    print("Exit of main thread...")

if __name__ == "__main__":
    main()