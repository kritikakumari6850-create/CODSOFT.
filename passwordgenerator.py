import string
import secrets

def generate_password(length, use_uppercase, use_numbers, use_special):
    """
    Generates a random password based on user-specified criteria.
    """
    # Base character set (always include lowercase)
    characters = string.ascii_lowercase
    
    # Expand character set based on user preferences
    if use_uppercase:
        characters += string.ascii_uppercase
    if use_numbers:
        characters += string.digits
    if use_special:
        characters += string.punctuation

    # Ensure the character pool isn't empty
    if not characters:
        return "Error: No character types selected."

    # Generate a cryptographically secure random password
    password = ''.join(secrets.choice(characters) for _ in range(length))
    return password

def main():
    print("--- Welcome to the Secure Password Generator ---")
    
    # 1. User Input: Password Length
    while True:
        try:
            length = int(input("Enter the desired password length (e.g., 12): "))
            if length < 4:
                print("For security, a password should be at least 4 characters long.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    # 2. User Input: Complexity Settings
    print("\nConfigure Password Complexity:")
    use_uppercase = input("Include uppercase letters? (y/n): ").lower() == 'y'
    use_numbers = input("Include numbers? (y/n): ").lower() == 'y'
    use_special = input("Include special characters? (y/n): ").lower() == 'y'

    # 3. Generate Password
    password = generate_password(length, use_uppercase, use_numbers, use_special)

    # 4. Display the Password
    print("\n" + "="*30)
    print(f"Generated Password: {password}")
    print("="*30)

if __name__ == "__main__":
    main()