Check =lambda ino1: True  if ino1%5==0 else False

def main():
    result=0

    result = Check(15)
    print(result)

if __name__=="__main__":
    main()