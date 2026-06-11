from datetime import datetime

# Ввод имени

while True:

    name = input("Атыңыз: ")

    if name.strip():

        break

    print("Қате! Ат бос болмауы керек.")

# Ввод возраста

while True:

    age = input("Жасыңыз: ")

    if age.isdigit() and int(age) >= 0:

        age = int(age)

        break

    print("Қате! Жас оң сан болуы керек.")

# Ввод города

city = input("Қалаңыз: ")

# Вывод данных

print("\nЕнгізілген мәліметтер:")

print("Аты:", name)

print("Жасы:", age)

print("Қаласы:", city)

# Запись в лог-файл

current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

with open("log.txt", "a", encoding="utf-8") as file:

    file.write(f"[{current_time}]\n")

    file.write("Пайдаланушы тіркелді\n")

    file.write(f"Аты: {name}\n")

    file.write(f"Жасы: {age}\n")

    file.write(f"Қаласы: {city}\n\n")

# Статистика

with open("log.txt", "r", encoding="utf-8") as file:

    lines = file.readlines()

user_count = 0

last_name = ""

last_time = ""

for i in range(len(lines)):

    if "Пайдаланушы тіркелді" in lines[i]:

        user_count += 1

    if lines[i].startswith("[") and lines[i].endswith("]\n"):

        last_time = lines[i].strip()[1:-1]


        last_name = lines[i].replace("Аты:", "").strip()

print("\n===== Статистика =====")

print("Тіркелген пайдаланушылар саны:", user_count)

print("Соңғы пайдаланушы:")

print("Аты:", last_name)

print("Соңғы әрекет:")

print(last_time)