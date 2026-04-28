class User:
    def __init__(self, username, pin_hash, balance=0):
        self.username = username
        self.pin_hash = pin_hash
        self.balance = balance

    def to_dict(self):
        return {
            "username": self.username,
            "pin_hash": self.pin_hash,
            "balance": self.balance
        }
