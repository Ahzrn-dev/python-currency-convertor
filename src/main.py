from decimal import Decimal, InvalidOperation

import requests

API_URL = "https://api.frankfurter.dev/v2/rate"


def get_exchange_rate(
    from_currency: str,
    to_currency: str,
) -> Decimal:
    """Fetch the latest exchange rate for a currency pair."""

    from_currency = from_currency.strip().upper()
    to_currency = to_currency.strip().upper()

    if (
        len(from_currency) != 3
        or len(to_currency) != 3
        or not from_currency.isalpha()
        or not to_currency.isalpha()
    ):
        raise ValueError(
            "Currency codes must contain exactly three letters."
        )

    if from_currency == to_currency:
        return Decimal("1")

    url = f"{API_URL}/{from_currency}/{to_currency}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json(parse_float=Decimal)

    except requests.RequestException as error:
        raise RuntimeError(
            "Unable to retrieve the exchange rate."
        ) from error

    if "rate" not in data:
        raise ValueError("Invalid or unsupported currency code.")

    return data["rate"]


def convert_currency(
    amount: Decimal,
    from_currency: str,
    to_currency: str,
) -> Decimal:
    """Convert an amount using the latest exchange rate."""

    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    rate = get_exchange_rate(
        from_currency,
        to_currency,
    )

    return amount * rate


def get_amount() -> Decimal:
    """Prompt the user until a valid amount is entered."""

    while True:
        user_input = input("Enter amount: ").strip()

        try:
            amount = Decimal(user_input)

        except InvalidOperation:
            print("Please enter a valid number.")
            continue

        if amount <= 0:
            print("Amount must be greater than zero.")
            continue

        return amount


def main() -> None:
    """Run the command-line currency converter."""

    print("--- Currency Converter ---")

    while True:
        amount = get_amount()

        from_currency = input(
            "From currency code: "
        ).strip().upper()

        to_currency = input(
            "To currency code: "
        ).strip().upper()

        try:
            converted_amount = convert_currency(
                amount,
                from_currency,
                to_currency,
            )

            print(
                f"{amount:.2f} {from_currency} = "
                f"{converted_amount:.2f} {to_currency}"
            )

        except (ValueError, RuntimeError) as error:
            print(f"Error: {error}")

        continue_choice = input(
            "Do you want to convert another amount? (y/n): "
        ).strip().lower()

        if continue_choice != "y":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()