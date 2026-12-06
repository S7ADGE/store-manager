from models.product import Product


class CartItem:
    """Represent a product and its quantity inside the cart."""

    def __init__(self, product: Product, quantity: int) -> None:
        if not isinstance(product, Product):
            raise TypeError("Product must be an instance of Product.")
        
        if isinstance(quantity, bool) or not isinstance(quantity, int):
            raise TypeError("Quantity must be an integer.")
        
        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0.") 
        
        self.product = product
        self.quantity = quantity


    def subtotal(self) -> float:
        """Return the total price of this item."""
        return self.product.price * self.quantity


    def __str__(self) -> str:
        """Return a CLI-friendly description of the item."""
        return f"{self.product.name} x{self.quantity} - ${self.subtotal():.2f}"
