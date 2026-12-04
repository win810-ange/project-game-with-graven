"""
description :
############

c'est ici que les actions liées au jeu sont definies
comme 


##################
fonction principal

start => declenche le jeux et inject deux monstre dans le jeux 


game over => coupe le jeu surveillant la jauge du joueur 


update => charge tous les images dont nous avons besoin


###################
fonction secondaire

check_collision => surveille la collision des joueurs 


"""



from joueur import Joueur
from monster import Monster, Mummy, Alien
from commet_event import CometFallEvent
import pygame
from sound import SoundManager
from random import randint


#initialiser le joueur 
class Game:
    def __init__(self):
        self.is_playing = False

        self.all_players = pygame.sprite.Group()
        self.player = Joueur(self)


        self.sound_manager = SoundManager()
        self.all_players.add(self.player)

        #generer l'evenement 
        self.comet_event = CometFallEvent(self)

        #groupe de monstre 
        self.all_monsters = pygame.sprite.Group()
        self.pressed = {}

        self.score = 0
        self.i = 0


        

        
    def start(self):

        self.is_playing = True
        self.spawn_monster(Mummy)
        self.spawn_monster(Mummy)
        self.spawn_monster(Alien)
        self.comet_event.reset_percent()

    def add_score(self, score=10):
        self.score += score



    def game_over(self):
        #remmettre le jeux à neuf 
        self.all_monsters = pygame.sprite.Group()
        self.comet_event.all_comets = pygame.sprite.Group()
        self.player.health = self.player.max_health
        self.is_playing = False
        self.score = 0
        self.sound_manager.play("game_over")



    #la fonction principal du programme 
    def update(self, screen):
        #definir le score
        font = pygame.font.SysFont("monospace", 32)

        score_text = font.render(f"score: {self.score}", 1, (0, 0, 0))

        screen.blit(score_text, (20, 20))





        #charge l'image du player
        screen.blit(self.player.image, (self.player.rect))
        self.player.update_health_bar(screen, color=(111, 210, 46))
        print(self.player.health)    
        #charger la jauge de vie du joueur
        if self.player.health < 20:
            color = (255, 0, 0)
            self.player.update_health_bar(screen, color=(255, 0, 0))
        elif self.player.health < 50:
             color = (246, 247, 22)
             self.player.update_health_bar(screen, color=(246, 247, 22))
        
        







        #charge l'image 
        self.player.update_image()

        # #appliquer l'ensemble des images des comettes
        # self.comet_event.all_comets.draw(screen)
       

        #actualiser l'indicateur des commets
        self.comet_event.update_bar(screen)


        
        
        #permet de balancer des projectiles
        for projectile in self.player.all_projectil:
            projectile.move()
                
        
        #recupere les monstres de notre jeux
        for monster in self.all_monsters:
            monster.forward()
            monster.update_health_bar(screen)
            monster.update_image()


        #recuperer les commet 
        for comet in self.comet_event.all_comets:
            comet.fall()





        #imprimer les projectiles !
        self.player.all_projectil.draw(screen)
                
            
        #applique l'ensemble des monstre
        self.all_monsters.draw(screen)
        


        #appliquer des images en groupes
        self.comet_event.all_comets.draw(screen)






        #quand la touche est activé elle retrouve si c'est la touche fleche droite
        if self.pressed.get(pygame.K_RIGHT) and self.  player.rect.x < 1080:
        
            self.player.move_right()


        elif self.pressed.get(pygame.K_x):
            self.player.attack = 50


        #quand la touche est activé elle verifie si c'est la touche fleche gauche
        elif self.pressed.get(pygame.K_LEFT) and self.player.rect.x > 0:
            self.player.move_left()
    
        
        
        



    #check la collision des joueurs
    def check_collision(self, sprite, group):
        return pygame.sprite.spritecollide(sprite, group, False, pygame.sprite.collide_mask)



    #cree les monstre 
    def spawn_monster(self, monster_class):
        self.all_monsters.add()
        self.all_monsters.add(monster_class.__call__(self))



    