def main():
    print("-----Check your number-----")
    number = int(input("Enter your number:"))
    if number % 2 == 0:
        print(f" Your number {number} is even")
    else:
        print(f" Your number {number} is odd")

if __name__ == "__main__":
    main()