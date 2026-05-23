"""
Sentinel Network - Main Entry Point
Orchestrates the Pygame loop, handles user input, and synchronizes the simulation engine with the views.
"""
import pygame
import sys
from config import *
from simulation.engine import SimulationEngine

def main():
    pygame.init()
    screen = pygame.display.set_mode(
        (WINDOW_WIDTH, WINDOW_HEIGHT), 
        pygame.FULLSCREEN | pygame.HWSURFACE | pygame.DOUBLEBUF, 
        vsync=1
    )
    pygame.display.set_caption("Sentinel Network: Advanced Data Structures Simulation")
    clock = pygame.time.Clock()
    
    engine = SimulationEngine()
    
    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0  # Convert ms to seconds
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE: # Easy exit for fullscreen
                    running = False
            engine.handle_event(event)
            
        engine.update(dt)
        
        screen.fill((10, 11, 15)) # BG_DEEP
        engine.draw(screen)
        
        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
