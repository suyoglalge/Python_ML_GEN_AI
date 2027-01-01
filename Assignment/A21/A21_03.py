import threading

lock = threading.Lock()     #new

icount = 0


def updatecounter():

    global icount       #new

    print("Inside:",threading.current_thread().name)

    for i in range(0 , 100 , 1):

        with lock:
            icount = icount+1


def main():

    print("Inside main thread:",threading.current_thread().name)

    thread1 = threading.Thread(target=updatecounter)
    thread2 = threading.Thread(target=updatecounter)
    thread3 = threading.Thread(target=updatecounter)

    thread1.start()
    thread2.start()
    thread3.start()

    thread1.join()
    thread2.join()
    thread3.join()

    print("Final counter value:",icount)


if __name__=="__main__":
    main()