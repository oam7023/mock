def even_odd():
    '''Function to check if number is even or odd'''
    num = int(input("Enter a number"))
    if num%2==0:    #Checking if number is divisible by 2
        print(num,"is even")
    else:
        print(num,"is odd")
def sign():
    '''Function to check whether number is postive or negative'''
    num = int(input("Enter a number"))
    if num>=0:      #Checking if number is positive
        print(num,"is positive")
    else:
        print(num,"is negative")
def square():
    '''Function to square the number'''
    num = int(input("Enter a number"))
    sq=num*num      #Raising to power of 2
    print('Square of',num,'is',sq)
def cube():
    '''Function to cube the number'''
    num = int(input("Enter a number"))
    num_cube=num**3 #Raising to power of 3
    print('Cube of',num,'is',num_cube)
def main():
    '''Function to print all the results'''
    even_odd()
    sign()
    square()
    cube()
main()


