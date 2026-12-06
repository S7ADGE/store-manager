from store import Store
from cli.manager_menu import add_products, manager_login
from cli.customer_menu import customer_menu


def main_menu(store: Store) -> None:
    """Run the main menu until the user chooses to exit."""
    while True:
        print("=================================")
        print("🛍️ MINI STORE MANAGEMENT SYSTEM")
        print("=================================")
        print("\n👋 Welcome! Please select your role:")
        print("1. Store Manager")
        print("2. Customer")
        print("3. Exit Program")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            if manager_login(): 
                add_products(store)

        elif choice == "2":
            customer_menu(store)

        elif choice == "3":
            print("\n👋 Goodbye! See you next time.")
            break
        
        else:
            print("\n\t❌ Invalid choice. Please enter 1, 2 or 3.\n")