from MiniGameEngine import GameObject, GameWorld

class Alien(GameObject):
    # variables de Clase (para todos los alien)
    todos_direccion = 1  # 1 = derecha, -1 = izquierda
    todos_velocidad = 1  # Velocidad horizontal inicial
    caida = 30           # Pixeles que bajan al llegar al borde
    limite_der = 1280    # Borde derecho
    limite_izq = 0       # Borde izquierdo
    ya_reboto = False    # Detecta rebote en el límite y evita rebotes múltiples
    limite_velocidad = 2 # Límite máximo de velocidad inicial
    
    # inicializamos el Alien
    def __init__(self, x, y):
        super().__init__(x, y, "Recursos/Alien.png", "Alien")
        self.margen = self.getWidth() // 2

    # manejamos las colisiones
    def onCollision(self, dt, gobj):
        tipo = gobj.getTipo()
        
        # si una bala impacta al alien se muere
        if tipo == "Bullet":
            # crea explosión en la posición del alien
            from Explosion import Explosion
            Explosion(self.getX(), self.getY())

            # agrega 100 puntos al marcador del juego cuando muere un Alien
            juego = GameWorld._getInstance() # obtiene la instancia del juego
            if hasattr(juego, "score"):      # verifica que el juego tiene el atributo "score"
                juego.score.add(100)

            # Destruir el alien
            self.destroy()
            print("Popin: PENCAAA (+100pts)")
            
        # si el alien impacta al jugador termina el juego
        elif tipo == "SpaceShip" or tipo == "SpaceShip_2":
            print("GAME OVER")
            # obtiene la instancia del juego y notifica el game over
            juego = GameWorld._getInstance()
            if hasattr(juego, "perdiste"):
                juego.perdiste()
            # destruir este alien para que no siga colisionando
            self.destroy()
            
    # manejamos actualizacion por frame
    def onUpdate(self, dt):
        x = self.getX()
        y = self.getY()

        tocar_borde = False
        
        # Detecta si un Alien tocó el borde de la pantalla
        if Alien.todos_direccion == 1 and x + self.margen >= self.limite_der:
            tocar_borde = True
        elif Alien.todos_direccion == -1 and x - self.margen <= self.limite_izq:
            tocar_borde = True

        if tocar_borde and not Alien.ya_reboto:
            Alien.todos_direccion *= -1
            
            # Aumento de velocidad con límite
            Alien.todos_velocidad += 1
            if Alien.todos_velocidad > Alien.limite_velocidad:
                Alien.todos_velocidad = Alien.limite_velocidad
            
            Alien.ya_reboto = True
            self.bajar_todos_aliens()
            return

        x = x + (Alien.todos_velocidad * Alien.todos_direccion)
        self.setPosition(x, y)
        

    def bajar_todos_aliens(self):
        for obj in self._gw._gObjects:
            if obj.getTipo() == "Alien" and obj.__status__ == "alive":
                y_actual = obj.getY()
                x_actual = obj.getX()
                
                # Baja 30 pixeles
                y_nueva = y_actual + Alien.caida
                
                # Corrige posiciones horizontales para que no salgan de la pantalla
                if x_actual + obj.margen > Alien.limite_der:
                    x_actual = Alien.limite_der - obj.margen
                elif x_actual - obj.margen < Alien.limite_izq:
                    x_actual = Alien.limite_izq + obj.margen
                
                obj.setPosition(x_actual, y_nueva)
                
    # Resetear la bandera de rebote
    @classmethod
    def reset_bandera_rebote(cls):
        cls.ya_reboto = False