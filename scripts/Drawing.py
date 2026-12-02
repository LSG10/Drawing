import pygame as pg
from scripts.utiles import screen_res


class paint():

    def __init__(self,game,size):
        self.game = game
        self.size = size
        self.draw_canvas = pg.Surface((self.size[0],self.size[1]*0.8))
    
        self.display_canvas = pg.Surface((self.size[0],self.size[1]*0.2))
        self.draw_canvas.fill((0,0,0))
        self.display_canvas.fill((255,255,255))


    def display(self,surf):
        surf.blit(self.draw_canvas,(0,0))
        surf.blit(self.display_canvas,(0,self.size[1]*0.8))




    def screenshot(self,count):
        temp = pg.Rect(0 , 0 , self.game.final_size[0] , self.game.final_size[1]*0.8)
        sub = self.game.screen.subsurface(temp)
        pg.image.save(sub, f"screenshot{count}.jpg")

    def straightline(self,surf):
        #if a rememeber last time it differeed between lines circles etc 
        pass
    def circle(self,surf):
        pass
    def freedrawing(self,click,pos):
        if click[0] == 1:
            canvas_x = pos[0] * self.size[0] / self.game.final_size[0] 
            canvas_y = pos[1] * self.size[1] / self.game.final_size[1]
            #print (f"pos[0]:{pos[0]} self.game.dis_sizes[0]{self.game.dis_sizes[0]} self.sizes {self.size[0]}")
            if (pos[0] >= 0 and pos[0] <= self.size[0]) and (pos[1] >= 0 and pos[1] <=self.size[1]*0.8 ):
                pg.draw.circle(self.draw_canvas,(255,255,255),(canvas_x,canvas_y), (self.size[0] *0.01))

    def reset(self):
        self.draw_canvas.fill((0,0,255))


