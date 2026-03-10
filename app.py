import random
import string
import sys

def get_user_settings():
    """Gathers and validates user preferences for the password."""
    print("-" * 30)
    print(" PASSWORD GENERATOR PRO ")
    print("-" * 30)
    
    try:
        length = int(input("Enter desired password length (min 8): "))
        if length < 4:
            print("Length too short. Defaulting to 12.")
            length = 12
    except ValueError:
        print("Invalid input. Using default length of 12.")
        length = 12

    use_upper = input("Include uppercase? (y/n): ").lower() == 'y'
    use_nums = input("Include numbers? (y/n): ").lower() == 'y'
    use_syms = input("Include symbols? (y/n): ").lower() == 'y'
    
    return length, use_upper, use_nums, use_syms

def build_char_pool(upper, nums, syms):
    """Constructs the string of available characters based on settings."""
    pool = string.ascii_lowercase
    if upper:
        pool += string.ascii_uppercase
    if nums:
        pool += string.digits
    if syms:
        pool += string.punctuation
    return pool

def check_strength(pw):
    """Basic algorithm to score password strength out of 5."""
    score = 0
    if len(pw) >= 12: score += 2
    elif len(pw) >= 8: score += 1
    
    if any(c.isdigit() for c in pw): score += 1
    if any(c.isupper() for c in pw): score += 1
    if any(c in string.punctuation for c in pw): score += 1
    return score

def generate(length, pool):
    """Creates the random string."""
    if not pool:
        return "Error: No characters selected!"
    return "".join(random.choice(pool) for _ in range(length))

def display_results(password, score):
    """Prints a formatted summary of the generated password."""
    strengths = ["Very Weak", "Weak", "Fair", "Good", "Strong", "Excellent"]
    rating = strengths[score]
    
    print("\n" + "=" * 40)
    print(f"GENERATED PASSWORD: {password}")
    print(f"STRENGTH RATING:    {rating} ({score}/5)")
    print("=" * 40)

def main():
    """Main loop to allow generating multiple passwords."""
    while True:
        # 1. Get Settings
        len_pref, up_pref, num_pref, sym_pref = get_user_settings()
        
        # 2. Build Pool
        char_pool = build_char_pool(up_pref, num_pref, sym_pref)
        
        # 3. Generate
        result = generate(len_pref, char_pool)
        
        # 4. Score
        strength_score = check_strength(result)
        
        # 5. Output
        display_results(result, strength_score)
        
        # 6. Restart or Quit
        again = input("\nGenerate another? (y/n): ").lower()
        if again != 'y':
            print("Oombu daa!")
            sys.exit()

if __name__ == "__main__":
    main()
    