import random

def tebak_angka():
    print("--- Game Tebak Angka (Python) ---")
    angka_rahasia = random.randint(1, 10)
    
    tebakan = int(input("Tebak angka antara 1-10: "))
    
    if tebakan == angka_rahasia:
        print("Selamat! Tebakanmu benar! 🎉")
    else:
        print(f"Yah, salah. Angka yang benar adalah {angka_rahasia}. Coba lagi ya!")

tebak_angka()
