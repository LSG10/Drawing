import sys
import os
import pygame as pg
import tkinter
from scripts.utiles import screen_res
from scripts.Drawing import paint

root = tkinter.Tk()

os.environ['SDL_VIDEO_CENTERED'] = '1'
pg.init()


class Main():

    def __init__(self):
        self.clock = pg.time.Clock()
        self.res_list = [0,0,1]
        self.count = 100

        self.canvas = pg.Surface((root.winfo_screenwidth(),root.winfo_screenheight()))
        self.dis_sizes = (root.winfo_screenwidth(),root.winfo_screenheight())
        self.final_size = (root.winfo_screenwidth(),root.winfo_screenheight())

        self.screen = pg.display.set_mode(self.dis_sizes)

        self.button_image = pg.Surface((100,200))
        self.button_image.fill((255,0,0))

        self.draw = paint(self,self.final_size)

    def loop(self):
        run = True
        while run:
        

            for event in pg.event.get():
                if event.type == pg.KEYDOWN:
                    res_changed = False

                    if event.key == pg.K_SPACE:
                        self.draw.screenshot(self.count)
                        self.count += 1 

                
                    if event.key == pg.K_q:
                        run = False
                        pg.quit()
                        sys.exit()
                        #FUnction moving photos
                    if event.key == pg.K_p:
                        self.draw.reset()

                    if event.key == pg.K_z:
                        self.res_list = [1, 0, 0]  # 16:9
                        res_changed = True
                        print("16:9")
 
                    elif event.key == pg.K_x:
                        self.res_list = [0, 1, 0]  # 4:3
                        res_changed = True
                        print("4:3")
                    elif event.key == pg.K_c:
                        self.res_list = [0, 0, 1]  # Max
                        res_changed = True
                        print ("MAX")

                    if res_changed:
                        self.final_size = screen_res(self.dis_sizes, self.res_list)
                        self.screen = pg.display.set_mode(self.final_size)
                if event.type == pg.QUIT:
                    run = False

                
                if event.type == pg.MOUSEMOTION:
                    self.draw.freedrawing(event.buttons,event.pos)
                    print("hello")
                    print(f"event.pos{event.pos} + event.buttons{event.buttons} + event.touch{event.touch}")
                    
                        

                
                                    
                                    

            #change of size almost if i have to copy the rect scale down then start drawing normally as if all i do is scale
            #then the positioning will get messed up as well
            #So even though I am scaling down the canvas maybe i should just copy that screen then scale down so that it works
            #normally



            
            self.canvas.fill((40, 255, 80))
            
            self.draw.display(self.canvas)
            self.canvas.blit(self.button_image, (200, 50))
            self.scaled_canvas = pg.transform.scale(self.canvas, self.final_size)
            self.screen.blit(self.scaled_canvas, (0, 0))
            

            

            


            #update of screen
            pg.display.update()
            self.clock.tick(100000)

        pg.quit()
        #function moving photos
        

Main().loop()