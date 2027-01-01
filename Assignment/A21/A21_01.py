import threading


def prime(ino):

    print("Inside:",threading.current_thread().name)

    for i in range( 0 , len(ino) ,1):
        icount=0

        for j in range(1,ino[i]+1):
            if (ino[i]%j==0):
                icount = icount+1

        if(icount==2):
            print(ino[i])
    


def nonPrime(ino):

    print("Inside:",threading.current_thread().name)
    for i in range( 0 , len(ino) ,1):
            icount=0
    
            for j in range(1,ino[i]+1):
                if (ino[i]%j==0):
                    icount = icount+1
    
            if(icount!=2):
                print(ino[i])


def main():
    print("Inside main thread:",threading.current_thread().name)

    ArrayList = []
    ivalue=0
    
    isize = int(input("Enter number of element you want to insert :"))
    
    for i in range (0 , isize):
        ivalue = int(input("Enter the number :"))
        ArrayList.append(ivalue)


    prime_thread = threading.Thread(target=prime , args=(ArrayList,))
    nonprime_thread = threading.Thread(target=nonPrime , args=(ArrayList,))

    prime_thread.start()
    nonprime_thread.start()

    prime_thread.join()
    nonprime_thread.join()



if __name__=="__main__":
    main()
