import pygame
from pathlib import Path


BASE_DIR = Path(__file__).parent.parent

#definir une classe qui va s'occuper des animation 

class AnimateSprite(pygame.sprite.Sprite):


    def __init__(self, name, size=(200, 200)):
        super().__init__()
        self.size = size
        self.image = pygame.image.load(f"{BASE_DIR}/asset/{name}.png")

        self.image = pygame.transform.scale(self.image, size)
        self.current_image = 0
        self.images = animation.get(name)

        #activer de l'animation 
        self.animation = False


    def start_animation(self):
        self.animation = True


    #methode qui anime le sprite 
    def animate(self, loop=False):

        if self.animation:
            #passer à l'image suivante
            self.current_image += 1


            #verifier si on a fini les images 
            if self.current_image >=  len(self.images):
                #remettre l'image à zero 
                self.current_image = 0

                if loop is False:
                    #arreter l'evolution 
                    self.animation = False


            self.image = self.images[self.current_image]
            self.image = pygame.transform.scale(self.image, self.size)







    
#charger l'animation 
def load_animation(sprite_name):
    #charger les 24 images du sprites

    list_image = []
    path = f"{BASE_DIR}/asset/{sprite_name}/{sprite_name}"

    for num in range(1, 24):
        image_path = path+str(num)+".png"
        list_image.append(pygame.image.load(image_path))
    return list_image


animation = {
    'mummy':load_animation('mummy'),
    'player':load_animation("player"),
    'alien':load_animation("alien")
}