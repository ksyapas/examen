import unittest
from main import prefix_sums, find_first, exact_count


class TestSolution(unittest.TestCase):

    # Вход [0, 3, 0, 2].
    # Проверяем накопление сумм.
    # Ожидаем [0, 3, 3, 5].
    def test_sm(self):
        self.assertEqual(
            prefix_sums([0, 3, 0, 2]),
            [0, 3, 3, 5]
        )

    # Суммы [2, 5, 5, 7], цели [5, 8, 4].
    # Проверяем первые подходящие индексы.
    # Ожидаем [1, -1, 1].
    def test_first(self):
        sums = [2, 5, 5, 7]

        indices = [find_first(sums, goal) for goal in [5, 8, 4]]

        self.assertEqual(indices, [1, -1, 1])

    # Суммы [1, 4, 4, 4], цели [4, 3, 6].
    # Проверяем количество точных совпадений.
    # Ожидаем [3, 0, 0].
    def test_exact(self):
        sums = [1, 4, 4, 4]
        counts = []

        for goal in [4, 3, 6]:
            start = find_first(sums, goal)
            counts.append(exact_count(sums, goal, start))

        self.assertEqual(counts, [3, 0, 0])


if __name__ == "__main__":
    unittest.main()