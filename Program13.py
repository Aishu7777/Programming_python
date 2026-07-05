
def main():
    numbers = [12, 5, 8, 19, 20, 7]
    
    odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
    
    print(f"Original list: {numbers}")
    print(f"Odd numbers:   {odd_numbers}")

if __name__ == "__main__":
    main()