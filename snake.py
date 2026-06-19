import os
import random
import msvcrt

WIDTH = 20
HEIGHT = 15

UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

snake = [(WIDTH // 2, HEIGHT // 2)]
direction = RIGHT

food = (random.randint(0, WIDTH - 1), random.randint(0, HEIGHT - 1))
score = 0


def clear():
    os.system("cls")


def draw():
    clear()
    print(f"Score: {score}\n")

    print("#" * (WIDTH + 2))

    for y in range(HEIGHT):
        print("#", end="")
        for x in range(WIDTH):
            if (x, y) == snake[0]:
                print("@", end="")
            elif (x, y) in snake:
                print("O", end="")
            elif (x, y) == food:
                print("-", end="")
            else:
                print(" ", end="")
        print("#")

    print("#" * (WIDTH + 2))
    print("Use arrow keys. Game moves ONLY when you press a key.")


def spawn_food():
    while True:
        pos = (random.randint(0, WIDTH - 1), random.randint(0, HEIGHT - 1))
        if pos not in snake:
            return pos


def get_direction():
    global direction

    key = msvcrt.getch()

    if key == b'\xe0': 
        arrow = msvcrt.getch()

        if arrow == b'H' and direction != DOWN:
            return UP
        elif arrow == b'P' and direction != UP:
            return DOWN
        elif arrow == b'K' and direction != RIGHT:
            return LEFT
        elif arrow == b'M' and direction != LEFT:
            return RIGHT

    return None



while True:
    draw()

    print("\nPress an arrow key to move...")

    direction_change = None
    while direction_change is None:
        if msvcrt.kbhit():
            direction_change = get_direction()

    if direction_change:
        direction = direction_change

    head_x, head_y = snake[0]
    dx, dy = direction
    new_head = (head_x + dx, head_y + dy)

    if (
        new_head[0] < 0 or new_head[0] >= WIDTH or
        new_head[1] < 0 or new_head[1] >= HEIGHT or
        new_head in snake
    ):
        break

    snake.insert(0, new_head)

    if new_head == food:
        score += 1
        food = spawn_food()
    else:
        snake.pop()

clear()
print("GAME OVER")
print(f"Final Score: {score}")
