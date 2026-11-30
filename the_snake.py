import pygame
import random


# Настройки игрового поля
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Цвета
BOARD_BACKGROUND_COLOR = (0, 0, 0)
BORDER_COLOR = (93, 216, 228)
APPLE_COLOR = (255, 0, 0)
SNAKE_COLOR = (0, 255, 0)

# Направления движения
UP = (0, -GRID_SIZE)
DOWN = (0, GRID_SIZE)
LEFT = (-GRID_SIZE, 0)
RIGHT = (GRID_SIZE, 0)


class GameObject:
    """Базовый класс игровых объектов."""

    def __init__(self, position=None, body_color=None):
        """Инициализирует позицию и цвет объекта."""
        if position is None:
            position = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

        self.position = position
        self.body_color = body_color

    def draw(self, surface):
        """Метод отрисовки игрового объекта."""
        pass


class Apple(GameObject):
    """Класс яблока."""

    def __init__(self):
        """Создаёт яблоко и задаёт ему случайную позицию."""
        super().__init__(body_color=APPLE_COLOR)
        self.randomize_position()

    def randomize_position(self, occupied_positions=None):
        """Устанавливает случайную позицию яблока."""
        if occupied_positions is None:
            occupied_positions = []

        while True:
            position = (
                random.randrange(0, SCREEN_WIDTH, GRID_SIZE),
                random.randrange(0, SCREEN_HEIGHT, GRID_SIZE)
            )

            if position not in occupied_positions:
                self.position = position
                break

    def draw(self, surface):
        """Отрисовывает яблоко на игровом поле."""
        rect = pygame.Rect(
            self.position[0],
            self.position[1],
            GRID_SIZE,
            GRID_SIZE
        )
        pygame.draw.rect(surface, self.body_color, rect)


class Snake(GameObject):
    """Класс змейки."""

    def __init__(self):
        """Инициализирует начальное состояние змейки."""
        super().__init__(body_color=SNAKE_COLOR)

        self.length = 1
        self.positions = [self.position]
        self.direction = RIGHT
        self.next_direction = None

    def update_direction(self):
        """Обновляет направление движения змейки."""
        if self.next_direction is not None:
            opposite_direction = (
                -self.direction[0],
                -self.direction[1]
            )

            if self.next_direction != opposite_direction:
                self.direction = self.next_direction

            self.next_direction = None

    def move(self):
        """Перемещает змейку на одну ячейку."""
        head_x, head_y = self.get_head_position()

        new_x = (head_x + self.direction[0]) % SCREEN_WIDTH
        new_y = (head_y + self.direction[1]) % SCREEN_HEIGHT

        new_head = (new_x, new_y)

        self.positions.insert(0, new_head)

        if len(self.positions) > self.length:
            self.positions.pop()

        self.position = new_head

    def draw(self, surface):
        """Отрисовывает все сегменты змейки."""
        for position in self.positions:
            rect = pygame.Rect(
                position[0],
                position[1],
                GRID_SIZE,
                GRID_SIZE
            )
            pygame.draw.rect(surface, self.body_color, rect)

    def get_head_position(self):
        """Возвращает координаты головы змейки."""
        return self.positions[0]

    def reset(self):
        """Возвращает змейку в начальное состояние."""
        self.length = 1
        self.positions = [
            (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        ]
        self.position = self.positions[0]
        self.direction = RIGHT
        self.next_direction = None


def handle_keys(snake):
    """Обрабатывает нажатия клавиш управления."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

        elif event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_UP, pygame.K_w):
                snake.next_direction = UP

            elif event.key in (pygame.K_DOWN, pygame.K_s):
                snake.next_direction = DOWN

            elif event.key in (pygame.K_LEFT, pygame.K_a):
                snake.next_direction = LEFT

            elif event.key in (pygame.K_RIGHT, pygame.K_d):
                snake.next_direction = RIGHT


def main():
    """Запускает основной игровой цикл."""
    pygame.init()

    screen = pygame.display.set_mode(
        (SCREEN_WIDTH, SCREEN_HEIGHT)
    )

    pygame.display.set_caption('Змейка')

    clock = pygame.time.Clock()

    snake = Snake()
    apple = Apple()

    while True:
        clock.tick(20)

        handle_keys(snake)

        snake.update_direction()
        snake.move()

        # Проверяем столкновение змейки с собой.
        head = snake.get_head_position()

        if head in snake.positions[1:]:
            snake.reset()
            apple.randomize_position(snake.positions)

        # Проверяем, съела ли змейка яблоко.
        elif head == apple.position:
            snake.length += 1
            apple.randomize_position(snake.positions)

        # Очищаем игровое поле.
        screen.fill(BOARD_BACKGROUND_COLOR)

        # Отрисовываем объекты.
        apple.draw(screen)
        snake.draw(screen)

        # Обновляем экран.
        pygame.display.update()


if __name__ == '__main__':
    main()
