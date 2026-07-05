
def main():
    words = ["Python", "C", "Linux", "Embedded", "Yocto", "Automation"]
    
    filtered_words = list(filter(lambda s: len(s) > 5, words))
    
    print(f"Original list: {words}")
    print(f"Strings length > 5: {filtered_words}")

if __name__ == "__main__":
    main()