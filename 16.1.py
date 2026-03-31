# Задание №1: Класс Касса

class Cashbox:
    def __init__(self):
        self.money = 0

    def top_up(self, X):
        """Пополнить кассу на X."""
        if X <= 0:
            raise ValueError("Сумма пополнения должна быть положительной")
        self.money += X

    def count_1000(self):
        """Выводит количество целых тысяч в кассе."""
        return self.money // 1000

    def take_away(self, X):
        """Забрать X из кассы, если достаточно денег."""
        if X > self.money:
            raise ValueError("Недостаточно денег в кассе")
        self.money -= X