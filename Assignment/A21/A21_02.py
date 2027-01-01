import threading


def maximum_element(ino):

    print("Inside:",threading.current_thread().name)
    imax=ino[0]

    for i in range( 0 , len(ino) ,1):
        if(imax<ino[i]):
            imax = ino[i]

    print("Maximumm is :",imax)
        
    


def minimum_element(ino):

    print("Inside:",threading.current_thread().name)
    imin=ino[0]
    
    for i in range( 0 , len(ino) ,1):
        if(imin>ino[i]):
            imin = ino[i]

    print("Minimum is :",imin)


def main():
    print("Inside main thread:",threading.current_thread().name)

    ArrayList = []
    ivalue=0
    
    isize = int(input("Enter number of element you want to insert :"))
    
    for i in range (0 , isize):
        ivalue = int(input("Enter the number :"))
        ArrayList.append(ivalue)


    max_thread = threading.Thread(target=maximum_element , args=(ArrayList,))
    min_thread = threading.Thread(target=minimum_element , args=(ArrayList,))

    max_thread.start()
    min_thread.start()

    max_thread.join()
    min_thread.join()



if __name__=="__main__":
    main()