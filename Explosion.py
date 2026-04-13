from MiniGameEngine import GameObject

class Explosion(GameObject):
    def __init__(self, x, y):
        super().__init__(x, y, "Recursos/Explosion/1.png", "Explosion")
        
        # configuración de la animación
        self.total_frames = 10
        self.frame_actual = 1
        self.frames_por_imagen = 6  # 60 FPS / 10 frames = 6 frames por imagen (aprox 1 seg en total)
        self.contador_frames = 0
        self.animacion_terminada = False
        
    def onUpdate(self, dt):
        if self.animacion_terminada:
            self.destroy()
            return
        
        self.contador_frames += 1
        
        # cambiar de frame cada 6 actualizaciones (aprox 100ms)
        if self.contador_frames >= self.frames_por_imagen:
            self.contador_frames = 0
            self.frame_actual += 1
            
            if self.frame_actual > self.total_frames: # cuando llega al frame 10 se termina la animación
                self.animacion_terminada = True
            else:
                # cambiar la imagen al siguiente frame
                ruta_imagen = f"Recursos/Explosion/{self.frame_actual}.png"
                self.setShape(ruta_imagen)