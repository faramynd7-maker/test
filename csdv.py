import random


def russian_roulette():
    print("=== Русская рулетка ===\n")

    name = input("Введите ваше имя: ").strip()
    if not name:
        name = "Игрок"

    while True:
        try:
            bullets = int(input("Количество патронов в барабане (1-6): "))
            if 1 <= bullets <= 6:
                break
            print("Число должно быть от 1 до 6!")
        except ValueError:
            print("Введите целое число!")

    print(f"\n{name}, в барабане {bullets} из 6 патронов.")
    input("Нажмите Enter, чтобы крутануть барабан...")

    chamber = random.randint(0, 5)
    bullet_chambers = set(random.sample(range(6), bullets))

    print("\n* Барабан вращается... *\n")

    if chamber in bullet_chambers:
        print(f"💀 {name}, вы убиты!")
        print(f"Патрон был в каморе {chamber + 1}.")
    else:
        print(f"✅ {name}, вы живы!")
        print(f"Камора {chamber + 1} была пустой.")


if __name__ == "__main__":
    russian_roulette()
