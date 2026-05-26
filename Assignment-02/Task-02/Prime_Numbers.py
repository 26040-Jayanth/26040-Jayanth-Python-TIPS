def is_prime(num: int) -> bool:
    '''
    This function takes an integer as input and checks if the number is a prime number or not.
    Args:
        num (int): Integer to check

    Returns:
        bool: True if the number is prime, False otherwise
    '''
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

def filter_primes(arr: list[int]) -> list[int]:
    ''' 
    This function takes an array of integers and filters out the prime numbers by calling another function is_prime()
    Args:
        arr List[int]: Array of Integers

    Returns:
        List[int]: Array of integers(Prime numbers only)

    Raises:
        ValueError: If the input is not a list of integers.
    '''
    if not all(isinstance(x, int) for x in arr):
        raise ValueError("Input must be a list of integers.")
    prime = []
    for num in arr:
        if is_prime(num):
            prime.append(num)
    return prime

array = input("Enter the array of numbers: ").split()
a = [int(x) for x in array]
result = filter_primes(a)
print("Prime numbers in the array are: ", result)