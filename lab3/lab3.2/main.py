from model import parse_planet, parse_habitable_planet, parse_mining_planet
from view import display_planet

def main():
    try:
        with open("planets.txt", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                planet = (
                    parse_habitable_planet(line)
                    or parse_mining_planet(line)
                    or parse_planet(line)
                )
                if planet:
                    display_planet(planet)
                else:
                    print(f"Ошибка при обработке строки: {line}")
    except FileNotFoundError:
        print("Файл planets.txt не найден.")
    except Exception as e:
        print(f"Ошибка при запуске программы: {e}")

if __name__ == "__main__":
    main()
