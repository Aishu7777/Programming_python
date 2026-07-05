
from functools import reduce

def main():
    numbers = [1, 2, 3, 4, 5]
    
    product = reduce(lambda a, b: a * b, numbers)
    
    print(f"Numbers: {numbers}")
    print(f"Product: {product}")

if __name__ == "__main__":
    main()