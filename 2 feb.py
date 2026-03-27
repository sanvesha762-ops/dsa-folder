def factorial(n):
    #base case
    if n==0 or n==1:
        return 1
    #recursive case
    else:
        return n*factorial(n-1)
    num=int(input("Enter a number to find its factorial"))
    print("Factoral of a num","is",factorial(num))
    #End of program
    


