from models.product import Product


class Store:
    """Manage the products available in the store."""

    def __init__(self) -> None:
        self.products: list[Product] = []


    def find_product(self, name: str) -> Product | None:
        """Return the matching product, or None if it does not exist."""
        for product in self.products:
            if product.name.lower() == name.lower():
                return product

        return None


    def add_product(self, name: str, price: float, stock: int) -> Product:
        """Create a new product, add it to the store and return it."""
        if self.find_product(name) is not None:
            raise ValueError("Product already exists.")
        
        product = Product(name, price, stock)
        self.products.append(product)
        return product
        

    def list_products(self) -> list[Product]:
        """Return a copy of the product list."""
        return list(self.products)
    

    def has_available_products(self) -> bool:
        """Return True if at least one product is in stock."""
        for product in self.products:
            if product.stock > 0:
                return True

        return False