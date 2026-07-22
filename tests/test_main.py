from decimal import Decimal
from unittest.mock import Mock, patch

import pytest
import requests

from src.main import convert_currency, get_exchange_rate


@patch("src.main.requests.get")
def test_get_exchange_rate(mock_get: Mock) -> None:
    mock_response = Mock()
    mock_response.json.return_value = {"rate": Decimal("1.50")}
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    rate = get_exchange_rate("usd", "aud")

    assert rate == Decimal("1.50")
    mock_get.assert_called_once_with(
        "https://api.frankfurter.dev/v2/rate/USD/AUD",
        timeout=10,
    )


def test_same_currency_returns_one() -> None:
    assert get_exchange_rate("AUD", "AUD") == Decimal("1")


@patch("src.main.get_exchange_rate")
def test_convert_currency(mock_rate: Mock) -> None:
    mock_rate.return_value = Decimal("1.50")

    result = convert_currency(
        Decimal("100"),
        "USD",
        "AUD",
    )

    assert result == Decimal("150.00")


def test_convert_currency_rejects_zero() -> None:
    with pytest.raises(ValueError, match="greater than zero"):
        convert_currency(
            Decimal("0"),
            "USD",
            "AUD",
        )


@pytest.mark.parametrize(
    "currency",
    ["US", "USDD", "12A", ""],
)
def test_invalid_currency_code(currency: str) -> None:
    with pytest.raises(ValueError):
        get_exchange_rate(currency, "AUD")


@patch("src.main.requests.get")
def test_network_error(mock_get: Mock) -> None:
    mock_get.side_effect = requests.RequestException

    with pytest.raises(
        RuntimeError,
        match="Unable to retrieve",
    ):
        get_exchange_rate("USD", "AUD")