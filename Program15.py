
from functools import reduce

def main():
    numbers = [23, 84, 45, 92, 11, 67]
    
    max_element = reduce(lambda a, b: a if a > b else b, numbers)
    
    print(f"Numbers: {numbers}")
    print(f"Maximum: {max_element}")

if __name__ == "__main__":
    main()