import turtle

def koch_snowflake(t, length, depth):
    # Малює сніжинку Коха рекурсивно
    if depth == 0:
        t.forward(length)
    else:
        koch_snowflake(t, length/3, depth-1)
        t.left(60)
        koch_snowflake(t, length/3, depth-1)
        t.right(120)
        koch_snowflake(t, length/3, depth-1)
        t.left(60)
        koch_snowflake(t, length/3, depth-1)

def main_simple():
    # Отримуємо рівень рекурсії
    while True:
        try:
            depth = int(input("Введіть рівень рекурсії (0-4): "))
            if 0 <= depth <= 6:
                break
            else:
                print("Будь ласка, введіть число від 0 до 6")
        except ValueError:
            print("Будь ласка, введіть ціле число")
    
    # Налаштування
    screen = turtle.Screen()
    screen.title(f"Сніжинка Коха - рівень {depth}")
    screen.bgcolor("white")
    
    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    t.goto(-150, -90)
    t.pendown()
    t.color("blue")
    t.pensize(2)
    
    # Малюємо сніжинку (3 сторони)
    for _ in range(3):
        koch_snowflake(t, 300, depth)
        t.right(120)
    
    # Інформація
    t.penup()
    t.goto(0, -200)
    t.color("black")
    t.write(f"Рівень рекурсії: {depth}", align="center", font=("Arial", 14))
    
    screen.mainloop()

if __name__ == "__main__":
    main_simple()