import pyxel

class Board:
    def __init__(self, n_x: int, n_y: int) -> None:
        self.n_x = n_x
        self.n_y = n_y
        self.bits = [pyxel.rndi(-1, 1) for i in range(self.n_x * self.n_y)]
        self.ests = [-1 for i in range(self.n_x * self.n_y)]
