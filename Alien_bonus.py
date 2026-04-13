from MiniGameEngine import GameObject, GameWorld

class Alien_bonus(GameObject):
    # variables de Clase (para todos los alien)
    direccion = 1        # 1 = derecha, -1 = izquierda
    velocidad = 6        # Velocidad horizontal
    limite_der = 1280    # Borde derecho
    limite_izq = 0       # Borde izquierdo
    
    # inicializamos el Alien
    def __init__(self, x, y):
        super().__init__(x, y, "Recursos/Alien_bonus.png", "Alien_bonus")
        self.margen = self.getWidth() // 2

    # manejamos las colisiones
    def onCollision(self, dt, gobj):
        tipo = gobj.getTipo()
        
        # si una bala impacta al alien se muere
        if tipo == "Bullet":
            # crea explosión en la posición del alien
            from Explosion import Explosion
            Explosion(self.getX(), self.getY())

            # agrega 1000 puntos al marcador del juego cuando muere un Alien
            juego = GameWorld._getInstance() # obtiene la instancia del juego
            if hasattr(juego, "score"):      # verifica que el juego tiene el atributo "score"
                juego.score.add(1000)

            # Destruir el alien
            self.destroy()
            print("Don Saca: AY (+1000pts)")
            
    # manejamos actualizacion por frame
    def onUpdate(self, dt):
        x = self.getX()
        y = self.getY()
        
        x = x + (Alien_bonus.velocidad * Alien_bonus.direccion)
        if x > self.limite_der or x < self.limite_izq:  # si el alien sale horizontalmente se destruye
            self.destroy()
        else:
            self.setPosition(x, y)