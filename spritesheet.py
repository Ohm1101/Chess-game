
import pygame

class SpriteSheet:

    def __init__(self, filename):
        """Load the sheet."""
        try:
            self.sheet = pygame.image.load(filename).convert_alpha()
        except pygame.error as e:
            print(f"Unable to load spritesheet image: {filename}")
            raise SystemExit(e)


    def image_at(self, rectangle, colorkey = None):
        """Load a specific image from a specific rectangle."""

        cropped = self.sheet.subsurface(rectangle)
        scaled = pygame.transform.scale(cropped,(75,75))
        return scaled


    def images_at(self,widthofsheet=2000,heightofsheet=668,num_img_x=6,num_img_y=2):
        height_reduced=heightofsheet/num_img_y
        width_reduced=widthofsheet/num_img_x
        rects=[]
        x=0
        y=0
        for i in range(0,num_img_y):
            for k in range(0,num_img_x):
                rect=[x,y,width_reduced,height_reduced]
                rects.append(rect)
                x=x+width_reduced
            x=0
            y=y+height_reduced
        return [self.image_at(rect) for rect in rects]



    def load_strip(self, rect, image_count, colorkey = None):
        """Load a whole strip of images, and return them as a list."""
        tups = [(rect[0]+rect[2]*x, rect[1], rect[2], rect[3])
                for x in range(image_count)]
        return self.images_at(tups, colorkey)
    