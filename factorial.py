### Python Script

In this Python script, we will define a function `calculate_factorial` whic[4D[K
which calculates the factorial of a given number using recursion. The facto[5D[K
factorial of a positive integer n is equal to 1 when n equals 0 and it's de[2D[K
defined as n multiplied by all integers from 2 up to n.

Here's how you can use this function:

```python
# Function to calculate factorial
def factorial(n):
    # Base case: if n is less than or equal to 0, the result is 1
    if n <= 0:
        return 1
    # Recursive case: multiply n by (n-1)
    else:
        return n * factorial(n - 1)

# Test function with some numbers and their factorial values
print("Factorial of 3:", factorial(3))  # Output: 6

# Test function with number greater than 5
print("Factorial of 5:", factorial(5))  # Output: 120
```

### Running the Script

To run this script, make sure you have Python installed on your computer. T[1D[K
Then open your terminal or command prompt as an administrator.

Once you're done with your experiment, you can submit it by checking the "S[2D[K
"Submit Solution" button at the bottom of the screen.

