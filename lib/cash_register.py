#!/usr/bin/env python3


class CashRegister:
    """Simulates an e-commerce cash register with items, discounts, and voids."""

    def __init__(self, discount: int = 0):
        self._discount = 0
        self.discount = discount
        self.total = 0
        self.items: list[str] = []
        self.previous_transactions: list[dict] = []

    @property
    def discount(self) -> int:
        return self._discount

    @discount.setter
    def discount(self, value: int) -> None:
        if isinstance(value, bool) or not isinstance(value, int) or not (0 <= value <= 100):
            print("Not valid discount")
            return
        self._discount = value

    def _remove_last_items(self, item: str, quantity: int) -> None:
        removed = 0
        for index in range(len(self.items) - 1, -1, -1):
            if self.items[index] == item and removed < quantity:
                self.items.pop(index)
                removed += 1

    def _format_amount(self, amount: float) -> str:
        rounded = round(amount, 2)
        if rounded.is_integer():
            return str(int(rounded))
        return f"{rounded:.2f}".rstrip("0").rstrip(".")

    def add_item(self, item: str, price: float, quantity: int = 1) -> None:
        line_total = round(price * quantity, 2)
        self.total = round(self.total + line_total, 2)
        self.items.extend([item] * quantity)
        self.previous_transactions.append(
            {
                "item": item,
                "price": price,
                "quantity": quantity,
            }
        )

    def apply_discount(self) -> None:
        if self.discount <= 0 or not self.previous_transactions:
            print("There is no discount to apply.")
            return

        last_transaction = self.previous_transactions.pop()
        self._remove_last_items(
            last_transaction["item"],
            last_transaction["quantity"],
        )

        discounted_total = round(self.total * (1 - self.discount / 100), 2)
        self.total = int(discounted_total) if discounted_total.is_integer() else discounted_total
        print(f"After the discount, the total comes to ${self._format_amount(self.total)}.")

    def void_last_transaction(self) -> None:
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        last_transaction = self.previous_transactions.pop()
        self._remove_last_items(
            last_transaction["item"],
            last_transaction["quantity"],
        )

        updated_total = round(self.total - (last_transaction["price"] * last_transaction["quantity"]), 2)
        if abs(updated_total) < 1e-9:
            self.total = 0.0
        elif updated_total.is_integer():
            self.total = int(updated_total)
        else:
            self.total = updated_total