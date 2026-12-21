def Display(ino):
    
    for i in range(1,ino+1,1):

        if(i%2==0):

            print(i)

def main():
    Display(10)
    
if __name__=="__main__":
    main()