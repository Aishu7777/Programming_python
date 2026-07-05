
def main():
    maximum_of_two = lambda a, b: a if a > b else b
    
    num1, num2 = 12, 45
    print(f"Maximum of {num1} and {num2} is: {maximum_of_two(num1, num2)}")

if __name__ == "__main__":
    main()