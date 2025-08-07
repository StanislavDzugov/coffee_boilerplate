from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Drink:
    id: int
    name: str
    price: Decimal
