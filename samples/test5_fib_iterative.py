def get_fib(count):
    n1, n2 = 0, 1
    iteration = 0
    if count <= 0:
       print("Please enter a positive integer")
    elif count == 1:
       print("Fibonacci sequence upto", count, ":")
       print(n1)
    else:
       print("Fibonacci sequence:")
       while iteration < count:
           print(n1)
           nth = n1 + n2
           # update values
           n1 = n2
           n2 = nth
           iteration += 1

get_fib(10)
