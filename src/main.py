import os
from bank import BankSystem


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    input("\nDevam etmek icin Enter...")


bank = BankSystem()


while True:
    clear()
    print("BANKA SISTEMI")
    print("1) Giris Yap")
    print("2) Kayit Ol")
    print("3) Cikis")

    choice = input("Secim: ")

    if choice == "1":
        username = input("Kullanici adi: ")
        pin = input("PIN: ")

        user = bank.login(username, pin)

        if user:
            while True:
                clear()
                print(f"=== HOSGELDIN {user.username} ===")
                print("1) Bakiye Goruntule")
                print("2) Para Yatir")
                print("3) Para Cek")
                print("4) Cikis")

                c = input("Secim: ")

                if c == "1":
                    print(f"Bakiye: {user.balance:.2f} TL")
                    pause()

                elif c == "2":
                    try:
                        amt = float(input("Miktar: "))
                        bank.deposit(user, amt)
                    except ValueError:
                        print("Gecersiz giris")
                    pause()

                elif c == "3":
                    try:
                        amt = float(input("Miktar: "))
                        bank.withdraw(user, amt)
                    except ValueError:
                        print("Gecersiz giris")
                    pause()

                elif c == "4":
                    break

                else:
                    print("Gecersiz secim")
                    pause()

    elif choice == "2":
        username = input("Kullanici adi: ")
        pin = input("PIN: ")
        pin_confirm = input("PIN (tekrar): ")

        if pin != pin_confirm:
            print("PIN'ler eslesmiyor")
        else:
            bank.register(username, pin)
        pause()

    elif choice == "3":
        print("Cikis yapiliyor...")
        break

    else:
        print("Gecersiz secim")
        pause()
