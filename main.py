# Constants
MINIMUM_PRIME = 2


# Helper function to check if a single number is a prime number.
def number_is_prime(number):
    if number <= MINIMUM_PRIME:
        return False
    for divider in range(MINIMUM_PRIME, number):
        if number % divider == 0:
            return False
    return True


# Helper function to check if a single number is even and bigger than 2.
def is_even_and_bigger_than_two(number):
    if number > MINIMUM_PRIME:
        return number % 2 == 0
    else:
        return False


# Checks if number is dividable by two primes and prints the dividers if so.
def is_sum_of_two_primes(number):
    for first_number in range(MINIMUM_PRIME, number):
        is_first_prime = number_is_prime(first_number)
        if is_first_prime:
            second_number = number - first_number
            is_second_prime = number_is_prime(second_number)
            if is_second_prime:
                print(f"The number {number} equals to the sum of the primes {first_number} and {second_number}.")
                return True
    return False


def main():
    while True:
        try:
            input_number = int(input("Enter a number: "))
            if not is_even_and_bigger_than_two(input_number):
                raise ValueError
        except ValueError:
            print(f"Error: - Please enter an even number that is bigger than 2.")
        else:
            is_sum_of_two_primes(input_number)
            break


if __name__ == "__main__":
    main()
