
def main():
    largest_of_three = lambda a, b, c: a if (a >= b and a >= c) else (b if b >= c else c)
    
    # Example test
    n1, n2, n3 = 10, 35, 21
    print(f"Largest of {n1}, {n2}, and {n3} is: {largest_of_three(n1, n2, n3)}")

if __name__ == "__main__":
    main()