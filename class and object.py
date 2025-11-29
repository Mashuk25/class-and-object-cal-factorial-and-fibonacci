# Make a class that contains both factorial and fibonacci functions
class MathSeries:

    def factorial(self, n):
        result = 1                 # start with 1
        for i in range(1, n + 1):  # loop from 1 to n
            result = result * i    # multiply each number
        return result              # return the answer

    def fibonacci(self, n):
        a = 0                      # first number
        b = 1                      # second number
        series = []                # empty list to store numbers

        for i in range(n):         # repeat n times
            series.append(a)       # add current number to list
            a, b = b, a + b        # move to next numbers
        return series              # return the list


# ---- MAIN PROGRAM ----

obj = MathSeries()                          # create object of class

num = int(input("Enter a number: "))        # take input from user

print("Factorial =", obj.factorial(num))    # show factorial
print("Fibonacci Series =", obj.fibonacci(num))  # show fibonacci
