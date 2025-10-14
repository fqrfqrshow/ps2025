from model import parse_planet, parse_habitable_planet, parse_mining_planet
from view import display_planet

def main():
    try:
        with open("planets.txt", encoding="utf-8") as f:
            for line in f:
                planet = (
                    parse_planet(line)
                    or parse_habitable_planet(line)
                    or parse_mining_planet(line)
                )
                if planet:
                    display_planet(planet)
    except FileNotFoundError:
        print("Файл planets.txt не найден.")
    except Exception as e:
        print(f"Ошибка при запуске программы: {e}")

if __name__ == "__main__":
    main()
