from models.cartitem import CartItem
from models.product import Product


class Cart:
    """Manage the items selected by a customer."""

    def __init__(self) -> None:
        self.items: list[CartItem] = []


    def find_item(self, product_name: str) -> CartItem | None:
        """Return the matching cart item, or None if it is not in the cart."""
        for item in self.items:
            if item.product.name.lower() == product_name.lower():
                return item

        return None


    def add_to_cart(self, product: Product, quantity: int) -> None:
        """Add units of a product to the cart and update its stock."""
        if not isinstance(product, Product):
            raise TypeError("Product must be an instance of Product.")

        product.reduce_stock(quantity)
        item = self.find_item(product.name)

        if item is None:
            self.items.append(CartItem(product, quantity))

        else:
            item.quantity = item.quantity + quantity


    def remove_from_cart(self, product_name: str) -> None:
        """Remove a product from the cart and restore its stock."""
        item = self.find_item(product_name)

        if item is None:
            raise ValueError("Product is not in the cart.")

        item.product.increase_stock(item.quantity)
        self.items.remove(item)


    def total_price(self) -> float:
        """Return the total price of all items in the cart."""
        total = 0.0

        for item in self.items:
            total = total + item.subtotal()

        return total


    def view_cart(self) -> list[CartItem]:
        """Return a copy of the items in the cart."""
        return list(self.items)


    def clear(self) -> None:
        """Empty the cart without restoring stock (used after checkout)."""
        self.items.clear()