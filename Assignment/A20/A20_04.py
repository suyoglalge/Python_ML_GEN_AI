import threading

def SmallFun(name):
    icount=0

    for i in range(1 , len(name) , 1):

        if((name[i]>='a')and(name[i]<='z')):
            icount = icount +1

    print(icount)

def CapitalFun(name):
    icount=0
    
    for i in range(1 , len(name) , 1):
    
            if((name[i]>='A')and(name[i]<='Z')):
                icount = icount +1
    
    print(icount)

def DigitsFun(name):
    icount=0
    
    for i in range(1 , len(name) , 1):
    
        if((name[i]>='0')and(name[i]<='9')):
            icount = icount +1
    
    print(icount)


def main():

    string = input("Enter the string:")

    smallthread = threading.Thread(target=SmallFun , args=(string ,))
    capitalthread = threading.Thread(target=CapitalFun , args=(string ,))
    digitthread = threading.Thread(target=DigitsFun , args=(string ,))

    smallthread.start()
    capitalthread.start()
    digitthread.start()

    smallthread.join()
    capitalthread.join()
    digitthread.join()


    print("Exit of main thread...")

if __name__ == "__main__":
    main()