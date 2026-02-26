import pyxel

from modules.const import Const
from modules.board import Board

class App:
    def __init__(self) -> None:
        pyxel.init(Const.SCREEN_WIDTH, Const.SCREEN_HEIGHT)
        pyxel.mouse(True)

        self.board = Board(10, 10)

        pyxel.run(self.update, self.draw)

    def update(self) -> None:
        if pyxel.btnp(pyxel.KEY_Q):
            pyxel.quit()

    def draw(self) -> None:
        pyxel.cls(1)

App()
