maximum =lambda ino1 , ino2:ino1 if ino1>ino2 else ino2

def main():
    result=0

    result = maximum(4,23)
    print(result)

if __name__=="__main__":
    main()