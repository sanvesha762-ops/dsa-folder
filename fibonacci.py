def fibonacci(n):
    if n<=1:
        return n
    else:
        return fibonacci(n-1)+fibonacci(n-2)
    
terms=int(input("Enter a number to find its fibonacci value: "))
print("Fibonacci value of",terms,"is",fibonacci(terms))
for i in range(terms):
    print(fibonacci(i),end=" ")