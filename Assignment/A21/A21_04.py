import threading


def SumElement(ino):

    print("Inside:",threading.current_thread().name)
    isum=0

    for i in range( 0 , len(ino) ,1):
        isum = isum+ino[i]

    print(isum)
        
    


def ProductElement(ino):

    print("Inside:",threading.current_thread().name)
    iproduct=1
    
    for i in range( 0 , len(ino) ,1):
        iproduct = iproduct*ino[i]

    print(iproduct)


def main():
    print("Inside main thread:",threading.current_thread().name)

    ArrayList = []
    ivalue=0
    
    isize = int(input("Enter number of element you want to insert :"))
    
    for i in range (0 , isize):
        ivalue = int(input("Enter the number :"))
        ArrayList.append(ivalue)


    sum_thread = threading.Thread(target=SumElement , args=(ArrayList,))
    product_thread = threading.Thread(target=ProductElement , args=(ArrayList,))

    sum_thread.start()
    product_thread.start()

    sum_thread.join()
    product_thread.join()



if __name__=="__main__":
    main()