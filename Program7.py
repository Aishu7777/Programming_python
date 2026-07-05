
def main():
    divisible_by_5 = lambda x: x % 5 == 0
    
    num = 25
    print(f"Is {num} divisible by 5?: {divisible_by_5(num)}")

if __name__ == "__main__":
    main()