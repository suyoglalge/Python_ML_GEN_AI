def Area(radius , pi):
    result = None
    result = pi*radius*radius
    return result

def main():
    ans = Area(10.5 , 3.14)
    print("Area is:",ans)

    ans = Area(pi=3.14,radius=10.5)
    print("Area is:",ans)


if __name__=="__main__":
    main()