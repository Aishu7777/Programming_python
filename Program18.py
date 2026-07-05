
def main():
    numbers = [15, 3, 5, 30, 45, 22, 60]
    
    divisible_by_3_and_5 = list(filter(lambda x: x % 3 == 0 and x % 5 == 0, numbers))
    
    print(f"Original list: {numbers}")
    print(f"Divisible by 3 and 5: {divisible_by_3_and_5}")

if __name__ == "__main__":
    main()