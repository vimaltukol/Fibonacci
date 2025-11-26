def fibonacci_sum(n):
    fib_series = [0, 1]
    while len(fib_series) < n:
        fib_series.append(fib_series[-1] + fib_series[-2])
    fib_sum = sum(fib_series[:n])
    return fib_series[:n], fib_sum

n = int(input("Enter the number of terms in the Fibonacci series: "))
fib_series, fib_sum = fibonacci_sum(n)
print("Fibonacci Series:", fib_series)
print("Sum of Fibonacci Series:",fib_sum)