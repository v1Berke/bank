import json
from user import User


def _hash_pin(pin):
    total = 0
    for i, ch in enumerate(pin):
        total += ord(ch) * (i + 1)
    return str(total)


class BankSystem:
    def __init__(self, file_name="data.json"):
        self.file_name = file_name
        self.users = self.load_users()

    def load_users(self):
        try:
            with open(self.file_name, "r") as f:
                data = json.load(f)
                return {
                    u["username"]: User(u["username"], u["pin_hash"], u["balance"])
                    for u in data
                }
        except FileNotFoundError:
            return {}
        except (ValueError, KeyError):
            print("Uyari: Veri dosyasi bozuk, sifirlaniyor.")
            return {}

    def save_users(self):
        with open(self.file_name, "w") as f:
            json.dump([u.to_dict() for u in self.users.values()], f, indent=4)

    def register(self, username, pin):
        if not username.strip():
            print("Kullanici adi bos olamaz")
            return False
        if not pin:
            print("PIN bos olamaz")
            return False
        if username in self.users:
            print("Kullanici zaten var")
            return False

        self.users[username] = User(username, _hash_pin(pin))
        self.save_users()
        print("Kayit basarili")
        return True

    def login(self, username, pin):
        user = self.users.get(username)
        if not user:
            print("Kullanici bulunamadi")
            return None

        if user.pin_hash == _hash_pin(pin):
            return user

        print("Hatali PIN")
        return None

    def deposit(self, user, amount):
        if amount <= 0:
            print("Gecersiz miktar")
            return False

        user.balance = round(user.balance + amount, 2)
        self.save_users()
        print("Para yatirildi")
        return True

    def withdraw(self, user, amount):
        if amount <= 0:
            print("Gecersiz miktar")
            return False

        if amount > user.balance:
            print("Yetersiz bakiye")
            return False

        user.balance = round(user.balance - amount, 2)
        self.save_users()
        print("Para cekildi")
        return True
