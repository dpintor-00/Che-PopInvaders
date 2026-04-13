from MiniGameEngine import GameObject

class Bullet(GameObject):
    # inicializamos la Bala
    def __init__(self, x, y):
        super().__init__(x, y, "Recursos/Bullet.png", "Bullet")

    # actualizamos el estado de la Bala en cada frame
    def onUpdate(self, dt):
        x = self.getX()
        y = self.getY()

        y = y - 10
        if y < 0:  # si la bala sale del tope superior de la pantalla, se destruye
            self.destroy()
        else:
            self.setPosition(x, y)

    # manejamos las colisiones
    def onCollision(self, dt, gobj):
        tipo = gobj.getTipo()
        if tipo == "Alien":  # esto evita que las balas colisionen con las explosiones
            self.destroy()