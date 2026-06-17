def user_input():
    start_range = int(input("please type in the lower number: "))
    end_range = int(input("please type in the upper number: "))
    non_prime_info = input("Would you like additional information explaining why some numbers are not prime? [y/n]: ")
    if non_prime_info.lower().startswith("y"):
        show_non_prime_info = True
    else:
        show_non_prime_info = False
    return start_range, (end_range + 1), show_non_prime_info


def calculate_prime_numbers(prime_tool_data):  # indices: 0 = start, 1 = stop, 2 = show non-prime info
    for tested_number in range(prime_tool_data[0], prime_tool_data[1]):  # checks the number which is to be tested from lower to upper number
        if tested_number < 2:  # block numbers < 2
            continue
        divisor = 2
        while divisor * divisor <= tested_number:  # optimizing
            if (tested_number % divisor) == 0:
                if prime_tool_data[2]:
                    print(tested_number, "is not a prime number")
                    print(divisor, "times", tested_number // divisor, "is", tested_number)
                break
            divisor += 1
        else:
            print("the number", tested_number, "is prime")


def main():
    print('Welcome to the "prime-minister"-tool!')
    prime_tool_data = user_input()
    calculate_prime_numbers(prime_tool_data)
    print('Thank you for using "prime-minister"-tool!')


if __name__ == "__main__":
    main()

