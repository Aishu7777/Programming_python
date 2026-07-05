
def main():
    numbers = [1, 2, 3, 4, 5]
    
    squares = list(map(lambda x: x ** 2, numbers))
    
    print(f"Original list: {numbers}")
    print(f"Squares list:  {squares}")

if __name__ == "__main__":
    main()