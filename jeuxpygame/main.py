import pygame
from pathlib import Path
from  jeux import Game
import math 

# from pygame import sprite

BASE_DIR = Path(__file__).parent.parent









pygame.init()
#class de notre jeux

#definir une clock !
# clock = pygame.time.Clock()
# FPS = 60








pygame.display.set_caption("Comet fzil Game")
screen = pygame.display.set_mode((1080, 720))

background = pygame.image.load(f"{BASE_DIR}/asset/bg.jpg")

#charger le jeux
game = Game()


running = True



#importer et charger notre banniere
banner = pygame.image.load(f"{BASE_DIR}/asset/banner.png")
banner = pygame.transform.scale(banner, (500, 500))
banner_rect = banner.get_rect()
banner_rect.x = math.ceil(screen.get_width() /4)





#importer chrarger notre bouton pour activer le jeux
play_button = pygame.image.load(f"{BASE_DIR}/asset/button.png")
play_button = pygame.transform.scale(play_button, (400, 150))

play_button_rect = play_button.get_rect()

play_button_rect.x = math.ceil(screen.get_width()/3.33)
play_button_rect.y = math.ceil(screen.get_width()/3)




while running:
    #charger l'arriere plan
    screen.blit(background, (-800, -300))

    


    #verifier si le jeuc a commencé
    if game.is_playing:
        #declencher les instructions de la partis
        game.update(screen)
    
    else :
        #verifier si le jeux n'a pas commencé 
        screen.blit(play_button, (play_button_rect))
        screen.blit(banner, (banner_rect))









   

    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()

        #surveiller si une touche est appuyé attribuer true dans le cas vrai !
        elif event.type == pygame.KEYDOWN:
            game.pressed[event.key] = True

            if event.key == pygame.K_SPACE:
                game.player.launch_projectile()

        #surveiller si la meme touche est lévé et lui attribuer un false !
        elif event.type == pygame.KEYUP:
            game.pressed[event.key] = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            #verifie si le button est activé !
            if play_button_rect.collidepoint(event.pos):
                #mettre le jeu en mode lancé 
                if not game.is_playing:
                    game.start()    
                    #lancer le son du click 
                    game.sound_manager.play("click")


    # clock.tick(FPS)