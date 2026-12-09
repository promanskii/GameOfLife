import customtkinter as ctk
import tkinter as tk
from game import Game

ctk.set_appearance_mode('dark')
ctk.set_default_color_theme('dark-blue')

class App(ctk.CTk):
    def __init__(self, grid):
        super().__init__()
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
        self.button_tick = ctk.CTkButton(self.button_frame, text='⏭', width=button_width, font=ctk.CTkFont(size=button_font_size)).pack(side="left", padx=(10,5), pady=10, fill='both', expand=True)
        self.button_start = ctk.CTkButton(self.button_frame, text='▶', width=button_width, font=ctk.CTkFont(size=button_font_size)).pack(side="left",padx=5, pady=10, fill='both', expand=True)
        self.button_stop = ctk.CTkButton(self.button_frame, text='⏸', width=button_width, font=ctk.CTkFont(size=button_font_size)).pack(side="left",padx=5, pady=10, fill='both', expand=True)
        self.button_reset = ctk.CTkButton(self.button_frame, text='↺', width=button_width, font=ctk.CTkFont(size=button_font_size)).pack(side="left",padx=(5,10), pady=10, fill='both', expand=True)

        tk.Canvas(self.game_frame, bg='#1e1e1e', highlightthickness=0).pack(fill='both', expand=True)

    def draw_game(self, grid):
        

if __name__ == "__main__":
    App().mainloop()
