def Check(ino1 , ino2 , ino3):
    if((ino1>ino2)and(ino1>ino3)):
        return ino1
    elif((ino2>ino1)and(ino2>ino3)):
        return ino2
    else:
        return ino3

def main():
    result=0

    result = Check(15,19,17)
    print(result)

if __name__=="__main__":
    main()