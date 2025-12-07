import random
import time

def generate_card_number(bin_prefix: str, length: int = 16) -> str:
    """
    Generate a card number starting with the given BIN prefix.
    The total length of the card number is 16 digits.
    """
    number_length = length - len(bin_prefix)
    number = bin_prefix + ''.join(str(random.randint(0, 9)) for _ in range(number_length))
    return number

def generate_cvv() -> str:
    """Generate a random 3-digit CVV."""
    return f"{random.randint(100, 999)}"

def simulate_stripe_check(card_number: str, expiration_date: str, cvv: str, country: str):
    print("Starting live run Stripe CC Checker...")
    start_time = time.time()
    # Simulate processing delay
    time.sleep(2.84)
    end_time = time.time()
    elapsed = end_time - start_time

    print(f"Card Number: {card_number}")
    print(f"Expiration Date: {expiration_date}")
    print(f"CVV: {cvv}")
    print(f"Country: {country}")
    print("Response: Approved")
    print("Bin info: Mastercard credit bank")
    print(f"Processing took {elapsed:.2f} seconds")
    print("Card approved successfully generated.")

def main():
    bin_prefix = "51546200123"
    expiration_date = "09/27"
    country = "United States"

    print("Generate Stripe CC Checker")
    input("Enter your choice (press Enter to generate): ")

    card_number = generate_card_number(bin_prefix)
    cvv = generate_cvv()

    simulate_stripe_check(card_number, expiration_date, cvv, country)

if __name__ == "__main__":
    main()
