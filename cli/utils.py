def ask_until_valid(prompt, convert, validate):
    """Ask until the input can be converted and passes validation."""
    while True:
        try:
            value = convert(input(prompt))
            validate(value)
            return value
        
        except (TypeError, ValueError) as error:
            print(f"\n\t\t❌ Invalid input: {error}\n")