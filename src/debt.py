from decimal import Decimal, InvalidOperation
class Debt:

    def __init__(self, name, balance, interest_rate, monthly_payment):
        if not isinstance(name, str):
            raise TypeError("Debt name must be a string.")
        elif name.strip() == "":
            raise ValueError("Debt name cannot be empty.")

        self.name: str = name

        self.balance: Decimal = self._validate_decimal(
            balance, "Balance", is_monetary=True
        )
        self.interest_rate: Decimal = self._validate_decimal(
            interest_rate, "Interest rate"
        )
        self.monthly_payment: Decimal = self._validate_decimal(
            monthly_payment, "Monthly payment", is_monetary=True
        )

    @staticmethod
    def _validate_decimal(value, field_name: str, is_monetary: bool = False) -> Decimal:
        try:
            converted_value = Decimal(str(value))
        except InvalidOperation:
            raise ValueError(f"{field_name} must be a number")

        if not converted_value.is_finite():
            raise ValueError(f"{field_name} must be a finite number")

        if converted_value < 0:
            raise ValueError(f"{field_name} cannot be negative")

        #Validate monetary precision
        if is_monetary:
            try:
                rounded_value = converted_value.quantize(Decimal("0.01"))
            except InvalidOperation:
                raise ValueError(f"{field_name} exceeds supported monetary precision")

            if converted_value != rounded_value:
                raise ValueError(f"{field_name} cannot contain fractional cents")

        return converted_value

    def __str__(self) -> str:
        return (
            f"Debt Name: {self.name}\n"
            f"Outstanding Balance: ${self.balance:,.2f}\n"
            f"Annual Interest Rate: {self.interest_rate:,.2f}%\n"
            f"Monthly Payment: ${self.monthly_payment:,.2f}"
        )