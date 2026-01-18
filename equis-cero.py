import pygame
import sys
import os

# --- 1. Rutas Dinámicas ---
# Localización: C:\Users\Josue\Desktop\Equis-Cero
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def obtener_ruta(nombre_archivo):
    return os.path.join(BASE_DIR, 'static', nombre_archivo)

# --- 2. Inicialización ---
pygame.init()
pygame.mixer.init()
pygame.font.init()

WIDTH, HEIGHT = 450, 450
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Equis-Cero")

# --- 3. Carga de Recursos ---
TAM_PIEZA = 110 
CASILLA = 150 

try:
    # Imágenes (Ahora usamos .png con transparencia real)
    fondo = pygame.image.load(obtener_ruta('tictactoe_background.png')).convert()
    # .convert_alpha() es VITAL para que se vea la transparencia
    circulo = pygame.image.load(obtener_ruta('circle.png')).convert_alpha()
    equis = pygame.image.load(obtener_ruta('x.png')).convert_alpha()
    
    # Sonidos (Asegúrate de tener estos archivos)
    sonido_poner = pygame.mixer.Sound(obtener_ruta('Suspense #2.mp3')) 
    sonido_victoria = pygame.mixer.Sound(obtener_ruta('Celebration.mp3')) 
    
except Exception as e:
    print(f"Error cargando recursos: {e}")
    print("Asegúrate de que 'circle.png', 'x.png', etc. estén en la carpeta static.")
    sonido_poner = None
    sonido_victoria = None

# Ajuste de tamaño
fondo = pygame.transform.scale(fondo, (WIDTH, HEIGHT))
circulo = pygame.transform.scale(circulo, (TAM_PIEZA, TAM_PIEZA))
equis = pygame.transform.scale(equis, (TAM_PIEZA, TAM_PIEZA))

# --- 4. Coordenadas ---
OFFSET = (CASILLA - TAM_PIEZA) // 2 
coor = []
for fila in range(3):
    lista_fila = []
    for col in range(3):
        lista_fila.append(((col * CASILLA) + OFFSET, (fila * CASILLA) + OFFSET))
    coor.append(lista_fila)

# --- 5. Lógica del Juego ---
tablero = [['', '', ''], ['', '', ''], ['', '', '']]
turno = 'X'
ganador = None
fuente = pygame.font.SysFont('Arial', 50, bold=True)

def reiniciar():
    global tablero, turno, ganador
    tablero = [['', '', ''], ['', '', ''], ['', '', '']]
    turno = 'X'
    ganador = None

def verificar_ganador():
    for i in range(3):
        if tablero[i][0] == tablero[i][1] == tablero[i][2] != '': return True
        if tablero[0][i] == tablero[1][i] == tablero[2][i] != '': return True
    if tablero[0][0] == tablero[1][1] == tablero[2][2] != '': return True
    if tablero[0][2] == tablero[1][1] == tablero[2][0] != '': return True
    return False

# --- 6. Bucle Principal ---
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            reiniciar()

        if event.type == pygame.MOUSEBUTTONDOWN and not ganador:
            mx, my = event.pos
            col, fila = mx // CASILLA, my // CASILLA
            
            if 0 <= fila < 3 and 0 <= col < 3:
                if tablero[fila][col] == '':
                    tablero[fila][col] = turno
                    if sonido_poner: sonido_poner.play() 
                    
                    if verificar_ganador():
                        ganador = f"¡Gana {turno}!"
                        if sonido_victoria: sonido_victoria.play() 
                    elif all(c != '' for f in tablero for c in f):
                        ganador = "¡Empate!"
                    else:
                        turno = 'O' if turno == 'X' else 'X'

    screen.blit(fondo, (0, 0))
    for f in range(3):
        for c in range(3):
            if tablero[f][c] == 'X': screen.blit(equis, coor[f][c])
            elif tablero[f][c] == 'O': screen.blit(circulo, coor[f][c])
    
    if ganador:
        sombra = pygame.Surface((WIDTH, 120), pygame.SRCALPHA)
        sombra.fill((0, 0, 0, 200))
        screen.blit(sombra, (0, 165))
        txt = fuente.render(ganador, True, (255, 255, 255))
        screen.blit(txt, txt.get_rect(center=(WIDTH//2, HEIGHT//2)))

    pygame.display.update()
    clock.tick(30)