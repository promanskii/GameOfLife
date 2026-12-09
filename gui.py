import customtkinter as ctk
import tkinter as tk
from game import Game

ctk.set_appearance_mode('dark')
ctk.set_default_color_theme('dark-blue')

#TODO
class NewGamePopup(ctk.CTkToplevel):
    pass

class App(ctk.CTk):
    def __init__(self, game=None):
        super().__init__()

        if game is None:
            self.read_game_size()
        else:
            self.game = game
        
        self.id_grid = [[0]*len(self.game.grid[0]) for _ in range(len(self.game.grid))]
        self.after_id = None
        self.initial_grid = self.game.grid

        self.title('The Game of Life')
        self.geometry('400x500')
        self.minsize(400, 500)

        self.grid_rowconfigure(0, weight=3, uniform='rows')
        self.grid_rowconfigure(1, weight=1, uniform='rows')
        self.grid_columnconfigure(0, weight=1)

        self.game_frame = ctk.CTkFrame(self, height=600)
        self.game_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=(10,0))

        self.button_frame = ctk.CTkFrame(self)
        self.button_frame.grid(row=1, column=0, sticky='nsew', padx=10, pady=10)

        button_width = 80
        button_font_size = 24
        self.button_tick = ctk.CTkButton(self.button_frame, text='⏭', width=button_width, font=ctk.CTkFont(size=button_font_size), command=self.step, fg_color="#425ba6").pack(side="left", padx=(10,5), pady=10, fill='both', expand=True)
        self.button_start = ctk.CTkButton(self.button_frame, text='▶', width=button_width, font=ctk.CTkFont(size=button_font_size), command=self.start, fg_color="#425ba6")
        self.button_start.pack(side="left",padx=5, pady=10, fill='both', expand=True)
        self.button_stop = ctk.CTkButton(self.button_frame, text='⏸', width=button_width, font=ctk.CTkFont(size=button_font_size), command=self.stop, fg_color='grey')
        self.button_stop.pack(side="left",padx=5, pady=10, fill='both', expand=True)
        self.button_reset = ctk.CTkButton(self.button_frame, text='↺', width=button_width, font=ctk.CTkFont(size=button_font_size), command=self.reset, fg_color="#425ba6").pack(side="left",padx=(5,10), pady=10, fill='both', expand=True)

        self.game_canvas = tk.Canvas(self.game_frame, bg='#1e1e1e', highlightthickness=0)
        self.game_canvas.pack(fill='both', expand=True, padx=10, pady=10)
        self.game_canvas.bind('<Configure>', lambda event: self.draw_game())
        self.game_canvas.bind('<Button-1>', lambda event: self.on_canvas_click(event))
        self.update_idletasks()
        self.draw_game()        

    def read_game_size(self):
        dialog = ctk.CTkInputDialog(text="Enter game size as (WWxHH):", title="New Game")
        try:
            x, y = dialog.get_input().split('x')
            self.game = Game(int(y), int(x))
        except ValueError:
            self.read_game_size()
    
    def draw_game(self):
        self.game_canvas.delete('all')

        total_height = self.game_canvas.winfo_height()
        total_width = self.game_canvas.winfo_width()

        rows = self.game.rows
        cols = self.game.cols

        cell_size_w = total_width // (cols-2)
        cell_size_h = total_height // (rows-2)

        self.cell_size = min(cell_size_h, cell_size_w)
        pos_y = (total_height - self.cell_size * (rows-2)) // 2
        pos_x = (total_width - self.cell_size * (cols-2)) // 2

        self.start_x = pos_x  
        self.start_y = pos_y
        size = self.cell_size

        for row in range(1, rows-1):
            for col in range(1, cols-1):
                self.id_grid[row][col] = self.game_canvas.create_rectangle(pos_x, pos_y, pos_x + size, pos_y + size, fill=("#425ba6" if self.game.grid[row][col] else '#2f2f2f'), outline="#1e1e1e")
                pos_x += size
            pos_y += size
            pos_x = self.start_x

    def step(self):
        self.game.tick()
        self.draw_game()

    def run(self):
        self.step()
        self.after_id = self.after(500, self.run)
        
    def start(self):
        if self.after_id is None:
            self.initial_grid = self.game.grid
            self.button_start.configure(fg_color='grey')
            self.button_stop.configure(fg_color="#425ba6")            
            self.run()

    def stop(self):
        if self.after_id is not None:
            self.after_cancel(self.after_id)         
            self.after_id = None
            self.button_stop.configure(fg_color='grey')
            self.button_start.configure(fg_color="#425ba6")
            
    def reset(self):
        self.stop()
        self.game.grid = self.initial_grid
        self.draw_game() 
    
    def on_canvas_click(self, event):
        pos_x = event.x
        pos_y = event.y

        row = (pos_y - self.start_y) // self.cell_size
        col = (pos_x - self.start_x) // self.cell_size

        if row < self.game.rows and row >= 0 and col < self.game.cols and col >= 0:
            self.game.change_tile(row, col)
            self.draw_game()



if __name__ == "__main__":
    App().mainloop()
