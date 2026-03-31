# Задание №2: Класс Черепашка

class Turtle:
    def __init__(self, x=0, y=0, s=1):
        self.x = x
        self.y = y
        self.s = s   # шаг (количество клеток за ход)

    def go_up(self):
        """Увеличивает y на s."""
        self.y += self.s

    def go_down(self):
        """Уменьшает y на s."""
        self.y -= self.s

    def go_left(self):
        """Уменьшает x на s."""
        self.x -= self.s

    def go_right(self):
        """Увеличивает x на s (в условии опечатка, должно быть x)."""
        self.x += self.s

    def evolve(self):
        """Увеличивает шаг s на 1."""
        self.s += 1

    def degrade(self):
        """Уменьшает шаг s на 1, если s > 1, иначе выбрасывает ошибку."""
        if self.s <= 1:
            raise ValueError("Невозможно уменьшить шаг: s <= 1")
        self.s -= 1

    def count_moves(self, x2, y2):
        """
        Возвращает минимальное количество ходов для достижения точки (x2, y2).
        За один ход черепашка перемещается ровно на s клеток по горизонтали или вертикали.
        """
        dx = abs(x2 - self.x)
        dy = abs(y2 - self.y)
        # Количество шагов по каждой оси (округляем вверх)
        steps_x = (dx + self.s - 1) // self.s if dx > 0 else 0
        steps_y = (dy + self.s - 1) // self.s if dy > 0 else 0
        return steps_x + steps_y