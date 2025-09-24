#Name: Omkar Mahadik UID: 434001000
def triangle_type_checker():
    '''Function to check whether triangle is equilateral,isoceles,or scalene'''
    side1=int(input("Enter first side"))
    side2=int(input("Enter second side"))
    side3=int(input("Enter third side"))
    if side1==side2==side3:  #All 3 sides are equal
        print("Triangle is Equilateral")
    elif side1==side2 or side2==side3 or side1==side3: #Any 2 sides are equal 
        print("Triangle is Isoceles")
    else:
        print("Triangle is Scalene")
def main():
    triangle_type_checker()
main()

