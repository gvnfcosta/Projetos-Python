import pygame
import random
import asyncio
import platform

# Initialize Pygame
pygame.init()

# Constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
NUM_BARRIERS = 5
BARRIER_WIDTH = 50
BARRIER_HEIGHT = 50

# Global variables
bolinha_x = 390
bolinha_y = 290
barreiras_x = [0] * NUM_BARRIERS
barreiras_y = [0] * NUM_BARRIERS
som_batida = None

# Set up the display
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)

# Font for text
font = pygame.font.Font(None, 36)

def inicializar_barreiras():
    global barreiras_x, barreiras_y
    for i in range(NUM_BARRIERS):
        while True:
            barreiras_x[i] = random.randint(0, WINDOW_WIDTH - BARRIER_WIDTH)
            barreiras_y[i] = random.randint(0, WINDOW_HEIGHT - BARRIER_HEIGHT)
            # Ensure barriers don't overlap with the initial ball position
            if not (barreiras_x[i] >= bolinha_x - 50 and barreiras_x[i] <= bolinha_x + 50 and
                    barreiras_y[i] >= bolinha_y - 50 and barreiras_y[i] <= bolinha_y + 50):
                break

def verificar_colisao_barreira(x, y, reproduzir_som):
    for i in range(NUM_BARRIERS):
        if (x + 20 >= barreiras_x[i] and x <= barreiras_x[i] + BARRIER_WIDTH and
            y + 20 >= barreiras_y[i] and y <= barreiras_y[i] + BARRIER_HEIGHT):
            if reproduzir_som and som_batida:
                som_batida.play()
            return True
    return False

def controle():
    global bolinha_x, bolinha_y
    novo_x = bolinha_x
    novo_y = bolinha_y

    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
        novo_x -= 1
        if verificar_colisao_barreira(novo_x, bolinha_y, True):
            novo_x = bolinha_x
    if keys[pygame.K_d]:
        novo_x += 1
        if verificar_colisao_barreira(novo_x, bolinha_y, True):
            novo_x = bolinha_x
    if keys[pygame.K_w]:
        novo_y -= 1
        if verificar_colisao_barreira(bolinha_x, novo_y, True):
            novo_y = bolinha_y
    if keys[pygame.K_s]:
        novo_y += 1
        if verificar_colisao_barreira(bolinha_x, novo_y, True):
            novo_y = bolinha_y

    bolinha_x = novo_x
    bolinha_y = novo_y

def desenhar():
    screen.fill(WHITE)
    
    # Draw text
    text = font.render("Movimente a bolinha com W A S D", True, BLUE)
    screen.blit(text, (20, 50))
    
    # Draw ball
    pygame.draw.ellipse(screen, BLUE, (bolinha_x, bolinha_y, 20, 20))
    
    # Draw barriers
    for i in range(NUM_BARRIERS):
        pygame.draw.rect(screen, GREEN, (barreiras_x[i], barreiras_y[i], BARRIER_WIDTH, BARRIER_HEIGHT))
    
    pygame.display.flip()

async def main():
    global som_batida
    # Initialize barriers
    inicializar_barreiras()
    
    # Note: Sound loading is commented out due to Pyodide's file I/O restrictions.
    # In a real environment, you would load a sound file from a URL or resource.
    # som_batida = pygame.mixer.Sound("som_batida.wav")
    
    running = True
    FPS = 60
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
        
        controle()
        desenhar()
        await asyncio.sleep(1.0 / FPS)

if platform.system() == "Emscripten":
    asyncio.ensure_future(main())
else:
    if __name__ == "__main__":
        asyncio.run(main())