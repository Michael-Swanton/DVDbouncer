import pyautogui
import time
import random
import math
from pynput import keyboard

class DVDMouseBouncer:
    def __init__(self):
        pyautogui.PAUSE = 0 
        pyautogui.FAILSAFE = False 
        
        self.screen_width, self.screen_height = pyautogui.size()
        self.x = self.screen_width / 2
        self.y = self.screen_height / 2
        
        self.current_speed = 6.0
        self.max_speed = 40.0 
        self.speed_multiplier = 1.15 
        
        angle = random.uniform(0, 2 * math.pi)
        self.dx = math.cos(angle) * self.current_speed
        self.dy = math.sin(angle) * self.current_speed
        
        self.is_running = True
        self.last_speed_up = time.time()

    def on_key_press(self, key):
        try:
            if key == keyboard.Key.esc or key.char == 'q':
                print("\nGraceful exit triggered. Stopping...")
                self.is_running = False
                return False 
        except AttributeError:
            pass

    def celebrate_corner(self):
        print("PERFECT CORNER HIT! Spinning!")
        radius = 40 
        
        for i in range(0, 360, 15): 
            rad = math.radians(i)
            cx = self.x + radius * math.cos(rad)
            cy = self.y + radius * math.sin(rad)
            pyautogui.moveTo(cx, cy, duration=0)
            time.sleep(0.01)
            
        self.dx *= 3
        self.dy *= 3

    def start(self):
        listener = keyboard.Listener(on_press=self.on_key_press)
        listener.start()
        
        print("DVD Bouncer V3.0 (Ultimate Edition) Started!")
        print("Press 'ESC' or 'Q' on your keyboard to stop.")
        
        while self.is_running:
            if time.time() - self.last_speed_up > 5.0:
                if self.current_speed < self.max_speed:
                    self.current_speed *= self.speed_multiplier
                    
                    magnitude = math.sqrt(self.dx**2 + self.dy**2)
                    if magnitude > 0:
                        self.dx = (self.dx / magnitude) * self.current_speed
                        self.dy = (self.dy / magnitude) * self.current_speed
                        
                    self.last_speed_up = time.time()
                    print(f"Speeding up! Current speed: {self.current_speed:.1f}")

            self.x += self.dx
            self.y += self.dy
            
            hit_x_wall = False
            hit_y_wall = False
            
            if self.x <= 0 or self.x >= self.screen_width - 1:
                self.dx = -self.dx
                self.x = max(0, min(self.x, self.screen_width - 1))
                hit_x_wall = True
                
            if self.y <= 0 or self.y >= self.screen_height - 1:
                self.dy = -self.dy
                self.y = max(0, min(self.y, self.screen_height - 1))
                hit_y_wall = True
                
            # THIS IS THE LINE THAT GOT CUT OFF LAST TIME:
            if hit_x_wall and hit_y_wall:
                self.celebrate_corner()
                
            pyautogui.moveTo(self.x, self.y, duration=0)
            time.sleep(0.016)

if __name__ == "__main__":
    try:
        app = DVDMouseBouncer()
        app.start()
    except KeyboardInterrupt:
        pass