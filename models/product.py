import math


class Product:
    """Represent a single product in the store."""

    def __init__(self, name: str, price: float, stock: int) -> None:

        self.name = name
        self.price = price
        self.stock = stock


    @staticmethod
    def validate_name(value: str) -> None:
        """Raise an error if the name is not a non-empty string."""
        if not isinstance(value, str):
            raise TypeError("Product name must be a string.")

        if not value.strip():
            raise ValueError("Product name cannot be empty.")


    @staticmethod
    def validate_price(value: float) -> None:
        """Raise an error if the price is not a finite positive number."""
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("Product price must be a number.")

        if not math.isfinite(value):
            raise ValueError("Product price must be finite.")

        if value <= 0:
            raise ValueError("Product price must be positive.")

    
    @staticmethod
    def validate_stock(value: int) -> None:
        """Raise an error if the stock is not a non-negative integer."""
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("Product stock must be an integer.")

        if value < 0:
            raise ValueError("Product stock cannot be negative.")


    @property
    def name(self) -> str:
        """Return the product name."""
        return self._name


    @name.setter
    def name(self, value: str) -> None:
        """Validate and set the product name."""
        self.validate_name(value)
        self._name = value


    @property
    def price(self) -> float:
        """Return the product price."""
        return self._price


    @price.setter
    def price(self, value: float) -> None:
        """Validate and set the product price."""
        self.validate_price(value)
        self._price = value


    @property
    def stock(self) -> int:
        """Return the product stock."""
        return self._stock


    @stock.setter
    def stock(self, value: int) -> None:
        """Validate and set the product stock."""
        self.validate_stock(value)
        self._stock = value
        

    
    def reduce_stock(self, quantity: int) -> None:
        """Decrease stock when units are added to a cart."""
        if isinstance(quantity, bool) or not isinstance(quantity, int):
            raise TypeError("Quantity must be an integer.")
        
        if not quantity > 0:
            raise ValueError("Quantity must be greater than 0.")
        
        if not quantity <= self.stock:
            raise ValueError("Not enough stock available")
        
        self.stock = self.stock - quantity

    
    def increase_stock(self, quantity: int) -> None:
        """Return units to stock when they are removed from a cart."""
        if isinstance(quantity, bool) or not isinstance(quantity, int):
            raise TypeError("Quantity must be an integer.")
        
        if not quantity > 0:
            raise ValueError("Quantity must be greater than 0.")
        
        self.stock += quantity

    
    def __str__(self) -> str:
        """Return a CLI-friendly description of the product."""
        return f"{self.name} - ${self.price:.2f} (Stock: {self.stock})" 
