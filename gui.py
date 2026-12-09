import customtkinter as ctk
import tkinter as tk
from game import Game

ctk.set_appearance_mode('dark')
ctk.set_default_color_theme('gold')

def pick(color):
    if isinstance(color, (list, tuple)):
        return color[1] if ctk.get_appearance_mode() == "Dark" else color[0]
    return color

COLOR_MAIN = pick(ctk.ThemeManager.theme["CTkButton"]["fg_color"])
COLOR_SECONDARY = pick(ctk.ThemeManager.theme["CTkButton"]["hover_color"])
COLOR_BG_MAIN = pick(ctk.ThemeManager.theme["CTk"]["fg_color"])
COLOR_BG_SECONDARY = pick(ctk.ThemeManager.theme["CTkFrame"]["fg_color"])      

class NewGamePopup(ctk.CTkToplevel):
    def __init__(self):
        super().__init__()
        self.resizable(False, False)
        self.title('New Game')
        self.result = (None, None)

        self.title_frame = ctk.CTkFrame(self)
        self.title_frame.grid(row=0, column=0, sticky='nsew')
        self.lbl_main = ctk.CTkLabel(self.title_frame, text="Enter the game's dimensions", font=ctk.CTkFont(size=16))
        self.lbl_main.pack(fill='both', pady=(10,10))

        self.entry_frame = ctk.CTkFrame(self)
        self.entry_frame.grid(row=1, column=0, sticky='nsew')
        self.entry_frame.columnconfigure(0, weight=1)
        self.entry_frame.columnconfigure(1, weight=1)
        self.entry_frame.rowconfigure(0, weight=1)
        self.entry_frame.rowconfigure(1, weight=1)

        self.lbl_width = ctk.CTkLabel(self.entry_frame, text='Width:')
        self.lbl_width.grid(row=0, column=0, sticky='wns', padx=21)

        self.lbl_height = ctk.CTkLabel(self.entry_frame, text='Height:')
        self.lbl_height.grid(row=0, column=1, sticky='wns', padx=11)

        self.entry_width = ctk.CTkEntry(self.entry_frame, width=80, placeholder_text='Number')
        self.entry_width.grid(row=1, column=0, sticky='nsew', padx=(20,10), pady=10)

        self.entry_height = ctk.CTkEntry(self.entry_frame, width=80, placeholder_text='Number')
        self.entry_height.grid(row=1, column=1, sticky='nsew', padx=(10,20), pady=10)

        self.btn_frame = ctk.CTkFrame(self)
        self.btn_frame.grid(row=2, column=0, sticky='nsew')

        self.btn_quit = ctk.CTkButton(self.btn_frame, text='Quit', command=self.on_quit_click)
        self.btn_quit.pack(side="left",padx=(20,10), pady=(10,20), fill='both', expand=True)

        self.btn_save = ctk.CTkButton(self.btn_frame, text='Save', command=self.on_save_click)
        self.btn_save.pack(side="left",padx=(10,20), pady=(10,20), fill='both', expand=True)
        self.btn_save.focus()
        self.btn_save.bind('<Return>', lambda e: self.on_save_click())

    def on_save_click(self):
        x, y = self.entry_height.get(), self.entry_width.get()
        if self.validate(x) and self.validate(y):
            self.result = (int(x), int(y))
            self.destroy()
        else:
            self.lbl_main.configure(text='Value must be a number beetwen 1 and 30!', text_color='red',  font=ctk.CTkFont(size=12))

    def on_quit_click(self):
        self.destroy()

    def validate(self, val: str) -> bool:
        if val.isdecimal():
            if int(val) > 0 and int(val) <= 30: return True
        return False

    def get_response(self):
        self.master.wait_window(self)
        return self.result

class App(ctk.CTk):
    def __init__(self, game=None):
        super().__init__()
        self.protocol("WM_DELETE_WINDOW", self.stop_app)

        if game is None:
            self.read_game_size()
        else:
            self.game = game
        
        self.after_id = None
        self.initial_grid = [r.copy() for r in self.game.grid]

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

        button_width = 60
        button_font_size = 24
        self.button_tick = ctk.CTkButton(self.button_frame, text='⏭', width=button_width, font=ctk.CTkFont(size=button_font_size), command=self.step)
        self.button_tick.pack(side="left", padx=(20,10), pady=20, fill='both', expand=True)
        self.button_start = ctk.CTkButton(self.button_frame, text='▶', width=button_width, font=ctk.CTkFont(size=button_font_size), command=self.start)
        self.button_start.pack(side="left",padx=10, pady=20, fill='both', expand=True)
        self.button_stop = ctk.CTkButton(self.button_frame, text='⏸', width=button_width, font=ctk.CTkFont(size=button_font_size), command=self.stop, state="disabled")
        self.button_stop.pack(side="left",padx=10, pady=20, fill='both', expand=True)
        self.button_reset = ctk.CTkButton(self.button_frame, text='↺', width=button_width, font=ctk.CTkFont(size=button_font_size), command=self.reset)
        self.button_reset.pack(side="left",padx=(10,20), pady=20, fill='both', expand=True)

        self.game_canvas = tk.Canvas(self.game_frame, bg=COLOR_BG_MAIN, highlightthickness=0)
        self.game_canvas.pack(fill='both', expand=True, padx=10, pady=10)
        self.game_canvas.bind('<Configure>', lambda event: self.draw_game())
        self.game_canvas.bind('<Button-1>', lambda event: self.on_canvas_click(event))
        self.update_idletasks()
        self.draw_game()        

    def read_game_size(self):
        dialog = NewGamePopup()
        x, y = dialog.get_response()
        if x is None or y is None: 
            self.destroy()
            return
        self.game = Game(x,y)
  
    
    def draw_game(self):
        self.game_canvas.delete('all')

        total_height = self.game_canvas.winfo_height()
        total_width = self.game_canvas.winfo_width()

        rows = self.game.rows
        cols = self.game.cols

        cell_size_w = total_width // cols
        cell_size_h = total_height // rows

        self.cell_size = min(cell_size_h, cell_size_w)
        pos_y = (total_height - self.cell_size * rows) // 2
        pos_x = (total_width - self.cell_size * cols) // 2

        self.start_x = pos_x  
        self.start_y = pos_y
        size = self.cell_size

        for row in range(rows):
            for col in range(cols):
                self.game_canvas.create_rectangle(pos_x, pos_y, pos_x + size, pos_y + size, fill=(COLOR_MAIN if self.game.get_tile(row, col) else COLOR_BG_SECONDARY), outline=COLOR_BG_MAIN)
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
            self.initial_grid = [r.copy() for r in self.game.grid] 
            self.run()
            self.button_start.configure(state="disabled")
            self.button_stop.configure(state="enabled")

    def stop(self):
        if self.after_id is not None:
            self.after_cancel(self.after_id)
            self.button_start.configure(state="enabled")
            self.button_stop.configure(state="disabled")        
            self.after_id = None
            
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

    def stop_app(self):
        if self.after_id is not None:
            self.after_cancel(self.after_id)         
            self.after_id = None
        self.destroy()

if __name__ == "__main__":
    App().mainloop()
