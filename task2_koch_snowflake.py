import turtle


def koch_curve(t: turtle.Turtle, length: float, level: int) -> None:
    # Базовий випадок рекурсії — просто пряма лінія
    if level == 0:
        t.forward(length)
        return

    # Кожен сегмент ділиться на чотири менші за принципом кривої Коха
    length /= 3
    koch_curve(t, length, level - 1)
    t.left(60)
    koch_curve(t, length, level - 1)
    t.right(120)
    koch_curve(t, length, level - 1)
    t.left(60)
    koch_curve(t, length, level - 1)


def draw_snowflake(level: int, size: float = 300) -> None:
    screen = turtle.Screen()
    screen.title(f"Сніжинка Коха (рівень {level})")

    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    # Зміщуємо старт, щоб сніжинка була по центру
    t.goto(-size / 2, size / 3)
    t.pendown()

    # Сніжинка складається з трьох кривих Коха
    for _ in range(3):
        koch_curve(t, size, level)
        t.right(120)

    t.hideturtle()
    screen.mainloop()


def get_level() -> int:
    # Запитуємо рівень рекурсії у користувача
    while True:
        try:
            level = int(input("Вкажіть рівень рекурсії (0 і більше): "))
            if level < 0:
                print("Рівень має бути невід'ємним числом.")
                continue
            return level
        except ValueError:
            print("Введіть ціле число.")


if __name__ == "__main__":
    draw_snowflake(get_level())
