import threading

def FirstEven():

    print("Inside thread:",threading.current_thread().name)
    for i in range(0 , 11 , 2):
        print(i)

def FirstOdd():

    print("Inside thread:",threading.current_thread().name)
    for i in range(1 , 10 , 2):
        print(i)


def main():

    print("Inside thread:",threading.current_thread().name)
    Even_thread = threading.Thread(target=FirstEven)
    Odd_thread = threading.Thread(target=FirstOdd)

    Even_thread.start()
    Odd_thread.start()

    Even_thread.join()
    Odd_thread.join()

if __name__ == "__main__":
    main()
