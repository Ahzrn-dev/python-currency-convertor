# Python Currency Converter

A command-line currency converter built with Python that retrieves real-time exchange rates using the Frankfurter API.

## Features

- Convert between any supported currencies
- Real-time exchange rates
- Input validation
- Graceful error handling
- Clean and modular code
- Unit tests with mocked API requests

## Technologies

- Python 3
- Requests
- Pytest
- Decimal

## Project Structure

```
python-currency-convertor/
│
├── src/
│   └── main.py
│
├── tests/
│   └── test_main.py
│
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Ahzrn-dev/python-currency-convertor.git
cd python-currency-convertor
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

macOS / Linux

```bash
source .venv/bin/activate
```

Windows

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python src/main.py
```

Example:

```
--- Currency Converter ---

Enter amount: 100
From currency code: USD
To currency code: AUD

100.00 USD = 142.80 AUD
```

## Running Tests

```bash
pytest
```

or

```bash
python -m pytest -v
```

## Example Test Output

```
============================= test session starts =============================

collected 9 items

9 passed

============================== 9 passed ==============================
```

## API

This project uses the **Frankfurter API** to retrieve up-to-date exchange rates.

https://frankfurter.dev/

## Future Improvements

- Historical exchange rates
- Currency list command
- Exchange rate caching
- Interactive menu
- Graphical user interface (GUI)
- Streamlit web application

## License

This project is licensed under the MIT License.
