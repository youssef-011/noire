"""Integer-cent quotes used by the future server-side pricing service."""
from dataclasses import dataclass

MAX_QUANTITY = 99


@dataclass(frozen=True)
class QuoteLine:
    unit_cents: int
    quantity: int

    def __post_init__(self) -> None:
        if self.unit_cents < 0 or not 1 <= self.quantity <= MAX_QUANTITY:
            raise ValueError("Invalid price or quantity")


def total_cents(lines: tuple[QuoteLine, ...], shipping_cents: int) -> int:
    if shipping_cents < 0:
        raise ValueError("Invalid shipping fee")
    return sum(line.unit_cents * line.quantity for line in lines) + (shipping_cents if lines else 0)
