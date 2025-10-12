import sys
import math

def is_perfect(n):
    """
    Determine if a given number is a perfect number.4

    A perfect number is a positive integer that is equal to the sum of its proper divisors
    (excluding the number itself).

    Args:
        n (int): The number to check.

    Returns:
        bool: True if n is a perfect number, False otherwise.

    Examples:
        >>> is_perfect(6)
        True
        >>> is_perfect(28)
        True
        >>> is_perfect(10)
        False

    Note:
        Numbers less than or equal to 1 are not considered perfect.
    """
    if n <= 1:
        return False
    divisor_sum = 1
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            divisor_sum += i
            if i != n // i:
                divisor_sum += n // i
    return divisor_sum == n

def perfect_number_sum(start, end):
    """
    Calculate the sum of all perfect numbers in a given range.

    Args:
        start (int): The starting number of the range (inclusive).
        end (int): The ending number of the range (inclusive).

    Returns:
        int: The sum of all perfect numbers between start and end (inclusive).
             Returns 0 if no perfect numbers are found.

    Examples:
        >>> perfect_number_sum(1, 30)
        34  # 6 + 28
        >>> perfect_number_sum(1, 5)
        0

    Note:
        Assumes start <= end. Uses is_perfect() to identify perfect numbers.
    """
    total = 0
    for num in range(start, end + 1):
        if is_perfect(num):
            total += num
    return total

def weight_converter(value, direction):
    """
    Convert a weight value between kilograms (kg) and pounds (lb).

    Args:
        value (float): The weight value to convert.
        direction (str): The conversion direction.
                         'K' or 'k' for kg to lb.
                         'P' or 'p' for lb to kg.

    Returns:
        float: The converted weight value, rounded to 2 decimal places.

    Raises:
        ValueError: If direction is invalid.

    Examples:
        >>> weight_converter(1.0, 'K')
        2.2
        >>> weight_converter(2.2, 'P')
        1.0

    Note:
        Uses conversion factor 1 kg = 2.20462 lb.
    """
    conversion_factor = 2.20462
    if direction.upper() == 'K':
        return round(value * conversion_factor, 2)
    elif direction.upper() == 'P':
        return round(value / conversion_factor, 2)
    else:
        raise ValueError("Invalid direction. Use 'K' for kg to lb or 'P' for lb to kg.")

def vowel_counter(text):
    """
    Count the number of vowels in a given text string.

    Vowels considered: a, e, i, o, u (both lowercase and uppercase).

    Args:
        text (str): The input text string.

    Returns:
        int: The total count of vowels in the text.

    Examples:
        >>> vowel_counter("Hello World")
        3
        >>> vowel_counter("aeiouAEIOU")
        10
    """
    vowels = set('aeiouAEIOU')
    return sum(1 for char in text if char in vowels)

def average_and_range():
    """
    Calculate the average and range of a user-provided list of numbers.

    Interactively prompts the user for the number of values and the values themselves.
    Handles input errors gracefully.

    Returns:
        tuple: A tuple of (average: float, range: float).
               Returns (None, None) if an error occurs (e.g., invalid input).

    Examples:
        (Interactive; no direct callable example, but simulates user input.)
        User enters: 3 values (1, 2, 3)
        Returns: (2.0, 2.0)

    Note:
        Range is calculated as max - min.
        Prints error messages to console on invalid input.
    """
    try:
        n = int(input("Enter the number of values: "))
        if n <= 0:
            raise ValueError("Number of values must be positive.")
        numbers = []
        for _ in range(n):
            num = float(input(f"Enter number {_ + 1}: "))
            numbers.append(num)
        avg = sum(numbers) / len(numbers)
        rng = max(numbers) - min(numbers)
        return avg, rng
    except ValueError as e:
        print(f"Error: {e}")
        return None, None

def string_reverser_with_count(text):
    """
    Reverse a given text string and count the number of words in it.

    Args:
        text (str): The input text string.

    Returns:
        tuple: A tuple of (reversed_text: str, word_count: int).
               Word count is based on splitting by whitespace.

    Examples:
        >>> string_reverser_with_count("Hello World")
        ('dlroW olleH', 2)
        >>> string_reverser_with_count("Python")
        ('nohtyP', 1)
    """
    reversed_text = text[::-1]
    word_count = len(text.split())
    return reversed_text, word_count

def specific_word_counter(file_path):
    """
    Count occurrences of specific target words in a text file.

    Target words: 'is', 'are', 'has', 'have' (case-insensitive).

    Args:
        file_path (str): The path to the text file.

    Returns:
        int or None: The count of target words if successful, None if an error occurs.

    Examples:
        (Assumes a file 'example.txt' with content containing the words.)
        >>> specific_word_counter('example.txt')
        5  # Hypothetical count

    Note:
        File is read in UTF-8 encoding.
        Prints error messages to console on file not found or read errors.
        Words are split by whitespace and compared lowercase.
    """
    target_words = {"is", "are", "has", "have"}
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read().lower()
        words = text.split()
        count = sum(1 for word in words if word in target_words)
        return count
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        return None
    except Exception as e:
        print(f"Error reading file: {e}")
        return None

def main():
    """
    Run the interactive menu for mathematical and string-processing functions.

    Displays a menu allowing the user to select and run one of the provided functions.
    Handles user input, errors, and loops until the user chooses to exit.

    Note:
        This is the entry point of the script. No direct return value.
        Uses sys.exit(0) on clean exit.
    """
    while True:
        print("\n=== Mathematical and String-Processing Functions Menu ===")
        print("1. Perfect Number Sum Calculator")
        print("2. Weight Unit Converter")
        print("3. Vowel Counter")
        print("4. Average and Range Finder")
        print("5. String Reverser with Word Count")
        print("6. Specific Word Counter (from file)")
        print("0. Exit")
        
        try:
            choice = int(input("Select a function (0-6): "))
            if choice == 0:
                print("Goodbye!")
                sys.exit(0)
            
            if choice < 1 or choice > 6:
                print("Invalid choice. Please select 1-6.")
                continue
            
            if choice == 1:
                start = int(input("Enter start of range: "))
                end = int(input("Enter end of range: "))
                result = perfect_number_sum(start, end)
                print(f"Sum of perfect numbers in range [{start}, {end}]: {result}")
            
            elif choice == 2:
                value = float(input("Enter weight value: "))
                direction = input("Enter direction ('K' for kg to lb, 'P' for lb to kg): ")
                result = weight_converter(value, direction)
                unit_from = "kg" if direction.upper() == 'K' else "lb"
                unit_to = "lb" if direction.upper() == 'K' else "kg"
                print(f"{value} {unit_from} = {result} {unit_to}")
            
            elif choice == 3:
                text = input("Enter text string: ")
                count = vowel_counter(text)
                print(f"Number of vowels: {count}")
            
            elif choice == 4:
                avg, rng = average_and_range()
                if avg is not None and rng is not None:
                    print(f"Average: {avg:.2f}, Range: {rng:.2f}")
            
            elif choice == 5:
                text = input("Enter text string: ")
                reversed_text, word_count = string_reverser_with_count(text)
                print(f"Reversed string: '{reversed_text}'")
                print(f"Word count: {word_count}")
            
            elif choice == 6:
                file_path = input("Enter the path to the sample text file: ")
                count = specific_word_counter(file_path)
                if count is not None:
                    print(f"Count of words ['is', 'are', 'has', 'have']: {count}")
            
            continue_choice = input("\nContinue? (y/n): ").lower()
            if continue_choice != 'y':
                print("Goodbye!")
                break
                
        except ValueError:
            print("Invalid input. Please enter a valid number.")
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
