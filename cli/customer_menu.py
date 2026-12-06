from store import Store
from models.cart import Cart



def show_products(store: Store) -> None:
    """Print the available products with their numbers."""
    print("Available products: ")

    for number, product in enumerate(store.list_products(), start=1):
        print(f"[{number}] {product}")


def release_cart(cart: Cart) -> None:
    """Return all remaining cart items to the store stock."""
    for item in cart.view_cart():
        cart.remove_from_cart(item.product.name)


def handle_add_to_cart(store: Store, cart: Cart) -> None:
    """Ask for a product and quantity, then add it to the cart."""
    if not store.has_available_products():
        print("\n\t\t❌ No products are available right now.")
        return
    
    while True:
        name = input("Enter product name (or press 'enter' to return customer portal): ").strip()
        if not name:
            return

        product = store.find_product(name)
        
        if product is None:
            print("\n\t\t❌ Product not found.\n")
            continue

        if product.stock == 0:
            print("\n\t\t❌ This product is out of stock.\n")
            continue

        break

    while True:   
        try:
            quantity = int(input("Enter quantity: "))
            cart.add_to_cart(product, quantity)
            break

        except (TypeError, ValueError) as error:
            print(f"\n\t\t❌ Invalid input: {error}\n")

    print(f"✅ Added {quantity} x {product.name} to cart.")


def handle_remove_from_cart(cart: Cart) -> None:
    """Ask for a product name and remove it from the cart."""
    items = cart.view_cart()

    if not items:
        print("\n\tYour cart is empty. Nothing to remove")
        return
    
    name = input("Enter product name to remove: ").strip()
    
    try:
        cart.remove_from_cart(name)

    except (TypeError, ValueError) as error:
        print(f"\n\t\t❌ {error}\n")
        return

    print(f"🗑️ Removed '{name}' from cart.")


def handle_view_cart(cart: Cart) -> None:
    """Print the cart items and the total price."""
    items = cart.view_cart()

    if not items:
        print("\n\tYour cart is empty.")

    else:
        print("🛒 Your cart:")

        for item in items:
            print(f"- {item}")

        total = cart.total_price()
        print(f"💰 Total: ${total:.2f}")


def handle_checkout(cart: Cart) -> None:
    """Print the final invoice and empty the cart."""
    items = cart.view_cart()

    if not items:
        print("\n\t❌ Your cart is empty. Nothing to check out.")
        return        

    print("🧾 Final Checkout:")

    for item in items:
        print(f"- {item}")

    print(f"💳 Total amount due: ${cart.total_price():.2f}")
    print("🎉 Thank you for shopping with us!")
    cart.clear()


def customer_menu(store: Store) -> None:
    """Run the customer portal until the customer returns to the main menu."""
    cart = Cart()

    while True:
        print("\n--------------------")
        print("🛍️ CUSTOMER PORTAL")
        print("--------------------")
        print("Hello, dear customer!")
        show_products(store)
        print("\nWhat would you like to do?")
        print("1. Add item to cart")
        print("2. Remove item from cart")
        print("3. View cart")
        print("4. Checkout")
        print("5. Return to main menu")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            handle_add_to_cart(store, cart)

        elif choice == "2":
            handle_remove_from_cart(cart)

        elif choice == "3":
            handle_view_cart(cart)
        
        elif choice == "4":
            handle_checkout(cart)

        elif choice == "5":
            release_cart(cart)
            print("Returning to main menu...\n")
            break
        
        else:
            print("\n\t\t❌ Invalid choice. Please enter a number from 1 to 5.\n")
