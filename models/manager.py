class Manager:
    """Represent the store manager account."""

    def __init__(self, username: str, password: str) -> None:
        if not isinstance(username, str):
            raise TypeError("Username must be a string.")
        
        self.username = username

        if not isinstance(password, str):
            raise TypeError("Password must be a string.")
        
        self.password = password


    def authenticate(self, username: str, password: str) -> bool:
        """Return True if the given credentials match this account."""
        if not isinstance(username, str) or not isinstance(password, str):
            raise TypeError("Username and password must be strings.")
        
        return username == self.username and password == self.password

        