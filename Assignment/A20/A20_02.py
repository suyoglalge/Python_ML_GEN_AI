import threading



def EvenFactor(ino):

    isum=0

    for i in range(2  , ino+1 , 2):

        if(ino%i==0):
            isum = isum+i

    print(isum)

def OddFactor(ino):

    isum=0

    for i in range(1  , ino+1 , 2):

        if(ino%i==0):
            isum = isum+i

    print(isum)


def main():

    print("Inside thread:",threading.current_thread().name)
    Even_thread = threading.Thread(target=EvenFactor , args=(8,))
    Odd_thread = threading.Thread(target=OddFactor, args=(8,))

    Even_thread.start()
    Odd_thread.start()

    Even_thread.join()
    Odd_thread.join()


    print("Exit from main")

if __name__ == "__main__":
    main()