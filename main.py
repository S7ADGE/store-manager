from cli.main_menu import main_menu
from store import Store


def main() -> None:
    """Create the store and start the program."""
    store = Store()
    main_menu(store)


if __name__ == "__main__":
    main()