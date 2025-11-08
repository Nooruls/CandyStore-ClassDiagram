class PaymentMethod:
    """Base class for payment types."""
    
    def __init__(self, method_name: str):
        self.method_name = method_name

    def process_payment(self, amount: float) -> bool:
        """Abstract method to process payments."""
        raise NotImplementedError
    
    def validate_amount(self, amount: float) -> bool:
        """Check that amount is greater than zero."""
        return amount > 0

class CreditCard(PaymentMethod):
    """Implements credit card payment."""
    
    def __init__(self, card_number: str, holder_name: str):
        super().__init__("Credit Card")
        self.card_number = card_number
        self.holder_name = holder_name

    def process_payment(self, amount: float) -> bool:
        """Process a credit card payment."""
        print(f"Charging ${amount:.2f} to card {self.card_number[-4:]}...")
        return True


class PayPal(PaymentMethod):
    """Implements PayPal payment."""
    
    def __init__(self, email: str):
        super().__init__("PayPal")
        self.email = email

    def process_payment(self, amount: float) -> bool:
        """Process a PayPal payment."""
        print(f"Processing PayPal payment of ${amount:.2f} from {self.email}...")
        return True
    
class ApplePay(PaymentMethod):
    """Implements Apple Pay payment."""

    def __init__(self, device_id: str):
        super().__init__("Apple Pay")
        self.device_id = device_id

    def process_payment(self, amount: float) -> bool:
        """Process an Apple Pay payment."""
        print(f"Processing Apple Pay payment of ${amount:.2f} from device {self.device_id}...")
        return True
    

def validate_amount(self, amount: float) -> bool:
    """Return True when amount > 0; otherwise False."""
    return amount > 0


