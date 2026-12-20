


def Area(radius=10.6 ,  pi=3.14 ):    #if call(12.7) it will go to radius ...and if(23.3 , 76.5) then radius,pi

    result = None
    result = pi*radius*radius
    return result

def main():
    ans = Area()
    print("Area is:",ans)

    
    ans = Area(10.5)
    print("Area is:",ans)

    ans= Area(10.5,7.5)
    print(ans)


if __name__=="__main__":
    main()