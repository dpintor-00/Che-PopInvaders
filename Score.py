from MiniGameEngine import GameWorld

class Score:
    # indicador de puntaje basado en texto sobre el canvas
    def __init__(self, x: int = 10, y: int = 10, font: tuple = ("Helvetica", 20, "bold"), color: str = "black"):
        self._gw = GameWorld._getInstance()
        self._canvas = self._gw._getCanvas()
        self._score = 0
        self._color = color
        self._font = font
        
        # crea el item de texto para el puntaje
        self._text_id = self._canvas.create_text(
            x, y,
            text=f"SCORE: {self._score}",
            font=font,
            fill=color,
            anchor="nw"  # alineación arriba-izquierda
        )

    def add(self, points: int = 1):
        # suma puntos al marcador
        self._score += points
        self._update()

    def set(self, points: int):
        # establece un valor exacto
        self._score = points
        self._update()

    def get(self) -> int:
        # obtiene el valor actual  
        return self._score

    def _update(self):
        # actualiza solo el texto sin recrear el objeto en el canvas
        self._canvas.itemconfig(self._text_id, text=f"SCORE: {self._score}")


