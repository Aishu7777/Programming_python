
from functools import reduce

def main():
    numbers = [10, 20, 30, 40]
    
    total_sum = reduce(lambda a, b: a + b, numbers)
    
    print(f"Numbers:  {numbers}")
    print(f"Addition: {total_sum}")

if __name__ == "__main__":
    main()