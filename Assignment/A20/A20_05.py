import threading



def serial():

    for i in range(1,51,1):
            print(i)

def reverse():

    for i in range(50 ,0,1):
        print(i)


def main():

    print("Inside thread:",threading.current_thread().name)
    threaad1 = threading.Thread(target=serial)
    thread2 = threading.Thread(target=reverse)

    threaad1.start()
    thread2.start()

    threaad1.join()
    thread2.join()


    print("Exit from main")

if __name__ == "__main__":
    main()