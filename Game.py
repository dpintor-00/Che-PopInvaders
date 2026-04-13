from MiniGameEngine import GameWorld
from SpaceShip import SpaceShip
from SpaceShip_2 import SpaceShip_2
from Alien import Alien
from Score import Score
from Alien_bonus import Alien_bonus
    
class GameMessage:
    # mensaje temporal que aparece centrado en pantalla con duración definida
    def __init__(self, font=("Impact", 48, "bold"), color="white"):
        self._gw = GameWorld._getInstance()
        self._canvas = self._gw._getCanvas()
        self._font = font
        self._color = color
        self._text_id = None
        self._active = False
        self._timer = 0
        
        # coordenadas mensaje centrado
        self._x = 640
        self._y = 360

    def mostrar(self, text: str, duration: float):
        # muestra un mensaje centrado por 'duration' segundos
        # elimina mensaje anterior si existe
        if self._text_id is not None:
            self._canvas.delete(self._text_id)
        
        # crear nuevo texto centrado
        self._text_id = self._canvas.create_text(
            self._x, self._y,
            text=text,
            font=self._font,
            fill=self._color,
            anchor="center"
        )
        self._active = True
        self._timer = duration

    def esconder(self):
        # funcion para ocultar el mensaje
        if self._text_id is not None:         # verifica si existe un mensaje en pantalla
            self._canvas.delete(self._text_id)
            self._text_id = None
        self._active = False
        self._timer = 0

    def onUpdate(self, dt: float):
        # actualiza temporizador, llama desde Game.onUpdate(dt)
        if self._active:
            self._timer -= dt
            if self._timer <= 0:   # cuando el contador llega a 0 oculta el mensaje con método hide()
                self.esconder()

    def esta_activo(self) -> bool:
        # verifica si el mensaje está activo actualmente
        return self._active

class Game(GameWorld):
    # estados del juego (máquina de estados)
    estado_inicial = "intro"        # mostrando "NIVEL X - INICIADO"
    estado_jugando = "playing"      # jugando normalmente
    estado_completado = "completed" # mostrando "NIVEL COMPLETADO"
    estado_game_over = "game_over"  # juego terminado, esperando input
    
    def __init__(self):
        # Inicializamos el mundo del juego
        super().__init__(1280, 720, title="Che-PopInvaders", bgpic="Recursos/Fondo.png")

        self.score = Score(x=15, y=15, color="red")  # coloca el indicador de puntaje en la esquina superior izquierda
        self.message = GameMessage()                 # maneja los mensajes que mostrará el juego
        self.bonus_spawneo = False                   # consulta si se generó un Alien bonus en el nivel
        self.bonus_referencia = None                 # referencia al Alien bonus activo para evitar que se multiplique

        # variables de clase para controlar niveles
        self.level = 1
        self.state = Game.estado_inicial
        
        # configura el primer nivel y muestra primer mensaje
        self.setear_nivel(1)
        self.message.mostrar("NIVEL 1 - INICIADO", 3.0)  # show pide (string [mensaje], float [tiempo que dura el mensaje])
        

        

    def contar_aliens_vivos(self) -> int:
        # cuenta cuántos aliens siguen vivos usando _gObjects
        count = 0
        for obj in self._gObjects:
            if obj.getTipo() == "Alien" and obj.__status__ == "alive":
                count += 1
        return count
    
    def borrar_aliens(self):
        # elimina todos los aliens del mundo para reiniciar oleada o el juego
        for obj in self._gObjects:
            if obj.getTipo() == "Alien" and obj.__status__ == "alive":
                obj.destroy()
                
    def borrar_jugadores(self):
        # elimina todos los jugadores, se va a llamar para reiniciar oleada o el juego
        for obj in self._gObjects:
            if obj.getTipo() == "StarShip" or "StarShip_2":
                obj.destroy()            
    
    def setear_nivel(self, level: int):
        # configura variables, spawnea aliens y jugadores para iniciar un nivel
        
        # resetea spawneo del alien bonus
        self.bonus_spawneo = False
        self.bonus_referencia = None
        
        # ajustar nuevo límite de velocidad
        Alien.limite_velocidad = 1*2 + level
        
        # resetear variables de clase de Alien (dirección, velocidad, rebote)
        Alien.todos_direccion = 1
        Alien.todos_velocidad = 1 + level*2
        Alien.ya_reboto = False
        
        # posiciones de los aliens 3 filas × 11 columnas (simplifica posicionamiento de los aliens)
        positions = []
        for row in range(3):         # ubica 3 hileras de aliens
            for col in range(11):    # ubica 11 columnas de aliens por cada hilera
                x = 100 + col * 100  # cada cuantos pixeles se separan horizontalmente | columnas
                y = 50 + row * 65    # cada cuantos pixeles se separan verticalmente   | filas
                positions.append((x, y))
        
        # crear nuevos aliens
        for x, y in positions:       # accede a las posiciones (coordenadas x, y) que tendrán los aliens en la lista positions
            Alien(x, y)              # spawnea los aliens en cada coordenada
            

        
        # agregamos a los jugadores
        SpaceShip(440, 680)
        SpaceShip_2(840, 680)
            

    def resetear_juego(self):
        # reinicia TODO el juego para una nueva partida
        self.score.set(0)           # usa el método .set(0) en Score.py para setear en 0
        self.borrar_aliens()        # limpia aliens viejos
        self.borrar_jugadores()     # elimina los jugadores
        
        self.level = 1
        self.state = Game.estado_inicial
        
        self.setear_nivel(1)                            # vuelve a iniciar el nivel 1
        self.message.mostrar("NIVEL 1 - INICIADO", 3.0)    # muestra el mensaje de inicio del nivel 1

    def perdiste(self):
        # activa el estado final GAME_OVER y muestra el menú de reinicio/salida
        self.state = Game.estado_game_over
        
        # muestra mensaje con opciones reiniciar y salir
        self.message.mostrar("GAME OVER\n[R] Reiniciar [S] Salir", 9999)
        
        # limpia aliens y jugadores restantes para que no sigan moviéndose
        self.borrar_aliens()
        self.borrar_jugadores()


    def siguiente_nivel(self):
        # avanza al siguiente nivel o muestra pantalla final
        if self.level < 7:
            self.level += 1
            self.borrar_jugadores()          # evita que al setear el nivel se dupliquen los StarShip
            self.state = Game.estado_inicial
            self.setear_nivel(self.level)  # aquí sube limite_velocidad de Alien
            self.message.mostrar(f"NIVEL {self.level} - INICIADO", 3.0)
        else:
            # nivel 5 completado -> pantalla final, accede a método get de Score para mostrar el puntaje alcanzado
            self.state = Game.estado_game_over
            self.message.mostrar(f"JUEGO COMPLETADO - PUNTAJE TOTAL {Score.get(self.score)}\n[R] Reiniciar [S] Salir", 9999)

    def onUpdate(self, dt):
        # actualiza mensaje temporal
        self.message.onUpdate(dt)
        
        # resetea bandera de rebote de aliens (verifica que topa en el borde de la pantalla)
        Alien.reset_bandera_rebote()
        
        # máquina de estados del juego
        if self.state == Game.estado_inicial:
            # espera a que desaparezca el mensaje de "NIVEL X - INICIADO"
            if not self.message.esta_activo():
                self.state = Game.estado_jugando
                
        elif self.state == Game.estado_jugando:
            nivel_impar = (self.level % 2 != 0)         # verificará si el nivel es impar para el alien bonus
            aliens_vivos = self.contar_aliens_vivos()
            
            # verifica que no queden aliens vivos para pasar al estado de juego completado y mostrar mensaje
            if aliens_vivos == 0:
                self.state = Game.estado_completado
                self.message.mostrar("NIVEL COMPLETADO", 3.0)
                
            elif aliens_vivos == 15 and not self.bonus_spawneo:
                hay_bonus_vivo = (
                    self.bonus_referencia is not None and
                    self.bonus_referencia.__status__ == "alive"
                )
                
                if not hay_bonus_vivo:
                    if nivel_impar:     # si el nivel es impar aparece bonus desde la derecha
                        self.bonus_referencia = Alien_bonus(1280, 32)
                        Alien_bonus.direccion = -1
                    else:               # si el nivel es par aparece bonus desde la izquierda
                        self.bonus_referencia = Alien_bonus(0, 32)
                        Alien_bonus.direccion = 1
                        
                    self.bonus_spawneo = True
                
        elif self.state == Game.estado_completado:
            # espera 3 segundos y avanza al siguiente nivel (verifica que el mensaje se oculta primero)
            if not self.message.esta_activo():
                self.siguiente_nivel()
                
        elif self.state == Game.estado_game_over:
            # Esperar input del jugador para (r) reiniciar o (s) salir
            if self.isPressed("r") or self.isPressed("R"):
                self.resetear_juego()
            elif self.isPressed("s") or self.isPressed("S"):
                self.exitGame()
        
        
        fps = round(1 / dt, 1)
        # print(fps)
        if self.isPressed("Escape"):
            self.exitGame()


# -- show time
game = Game()
game.gameLoop(60)