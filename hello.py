# hello.py — script Python de démonstration

import datetime

def main():
    print("Bienvenue !")
    prenom = input("Quel est ton prénom ? ")
    age = int(input("Quel est ton âge ? "))
    annee_naissance = datetime.datetime.now().year - age
    print(f"Bonjour {prenom}, tu es né(e) environ en {annee_naissance}.")

if __name__ == "__main__":
    main()
