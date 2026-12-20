


def Area( pi=3.14 ,radius ):    #function cha default argument should be at llast

    result = None
    result = pi*radius*radius
    return result

def main():
    ans = Area(10.5)
    print("Area is:",ans)

    
    ans = Area(10.5,7.5)
    print("Area is:",ans)

    ans= Area(pi=7.5,radius=10.5)
    print(ans)


if __name__=="__main__":
    main()