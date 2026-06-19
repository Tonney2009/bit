"""
My Secret Code Bit Scanner

This program explores binary representation and bitwise operations,
including scanning, comparing, flipping, shifting, and counting bits.
"""

from __future__ import annotations

MAX_BITS = 32


def to_binary(number: int, width: int = MAX_BITS) -> str:
    return f"{number & ((1 << width) - 1):0{width}b}"


def parse_integer(value: str) -> int:
    value = value.strip().lower()
    if value.startswith("0b"):
        return int(value, 2)
    if value.startswith("0x"):
        return int(value, 16)
    return int(value, 10)


def scan_bit(code: int, position: int) -> int:
    return (code >> position) & 1


def compare_bits(code: int, key: int, position: int) -> bool:
    return scan_bit(code, position) == scan_bit(key, position)


def flip_bit(code: int, position: int) -> int:
    return code ^ (1 << position)


def shift_left(code: int, count: int) -> int:
    return (code << count) & ((1 << MAX_BITS) - 1)


def shift_right(code: int, count: int) -> int:
    return code >> count


def count_bits(code: int) -> int:
    return bin(code & ((1 << MAX_BITS) - 1)).count("1")


def print_code_info(name: str, code: int) -> None:
    print(f"{name} = {code} (decimal)")
    print(f"{name} binary = {to_binary(code)}")
    print(f"{name} ones count = {count_bits(code)}")
    print()


def input_int(prompt: str) -> int:
    while True:
        try:
            return parse_integer(input(prompt))
        except ValueError:
            print("Invalid number. Enter decimal, 0b binary, or 0x hexadecimal.")


def input_bit_position() -> int:
    while True:
        position = input("Enter a bit position [0-31]: ")
        if not position.isdigit():
            print("Bit position must be a whole number.")
            continue
        position_int = int(position)
        if 0 <= position_int < MAX_BITS:
            return position_int
        print(f"Position must be between 0 and {MAX_BITS - 1}.")


def input_shift_count() -> int:
    while True:
        count = input("Enter shift count [0-31]: ")
        if not count.isdigit():
            print("Shift count must be a whole number.")
            continue
        count_int = int(count)
        if 0 <= count_int < MAX_BITS:
            return count_int
        print(f"Shift count must be between 0 and {MAX_BITS - 1}.")


def main() -> None:
    print("=== My Secret Code Bit Scanner ===")
    print("Enter a secret code and access key to explore bitwise operations.")
    print("You may type decimal, 0b binary, or 0x hexadecimal values.")
    print()

    secret_code = input_int("Secret code: ")
    access_key = input_int("Access key: ")
    print()

    while True:
        print("--- Menu ---")
        print("1. Show secret code and access key")
        print("2. Scan a single bit")
        print("3. Compare a bit between secret code and access key")
        print("4. Flip a bit in the secret code")
        print("5. Shift the secret code")
        print("6. Count bits in secret code or access key")
        print("7. Exit")
        choice = input("Choose an option [1-7]: ")
        print()

        if choice == "1":
            print_code_info("Secret code", secret_code)
            print_code_info("Access key", access_key)

        elif choice == "2":
            position = input_bit_position()
            value = scan_bit(secret_code, position)
            print(f"Bit {position} of secret code is {value}.")
            print(f"Binary: {to_binary(secret_code)}")
            print()

        elif choice == "3":
            position = input_bit_position()
            code_bit = scan_bit(secret_code, position)
            key_bit = scan_bit(access_key, position)
            result = compare_bits(secret_code, access_key, position)
            match_text = "matches" if result else "does not match"
            print(f"Secret code bit {position} = {code_bit}")
            print(f"Access key bit {position} = {key_bit}")
            print(f"The bits {match_text}.")
            print()

        elif choice == "4":
            position = input_bit_position()
            new_code = flip_bit(secret_code, position)
            print(f"Flipping bit {position}: {secret_code} -> {new_code}")
            print(f"Original binary: {to_binary(secret_code)}")
            print(f"New binary:      {to_binary(new_code)}")
            secret_code = new_code
            print()

        elif choice == "5":
            count = input_shift_count()
            direction = input("Shift left or right? (l/r): ").strip().lower()
            if direction == "l":
                shifted = shift_left(secret_code, count)
                print(f"Secret code << {count} = {shifted} (decimal)")
            elif direction == "r":
                shifted = shift_right(secret_code, count)
                print(f"Secret code >> {count} = {shifted} (decimal)")
            else:
                print("Invalid direction. Choose l or r.")
                print()
                continue
            print(f"Binary result: {to_binary(shifted)}")
            print()

        elif choice == "6":
            target = input("Count bits in secret code or access key? (s/a): ").strip().lower()
            if target == "s":
                count = count_bits(secret_code)
                print(f"Secret code has {count} one bits.")
            elif target == "a":
                count = count_bits(access_key)
                print(f"Access key has {count} one bits.")
            else:
                print("Invalid choice. Choose s or a.")
            print()

        elif choice == "7":
            print("Goodbye. Keep scanning bits!")
            break

        else:
            print("Option must be a number from 1 to 7.")
            print()


if __name__ == "__main__":
    main()
