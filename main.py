from game import Game

ROWS = 5
COLS = 5

def print_grid(grid):
    output = ''
    for row in range(1, ROWS-1):
        for col in range(1, COLS-1):
            if grid[row][col]: output += '#'
            else: output += ' '
        output += '\n'
    print(output)

gm = Game(ROWS, COLS)
gm.change_tile(0,0)
gm.change_tile(0,1)
gm.change_tile(1,0)
gm.change_tile(2,1)
gm.change_tile(1,2)
print('-----------------------')
print_grid(gm.grid)
print('-----------------------')
for i in range(3):
    gm.tick()
    print_grid(gm.grid)
    print('-----------------------')
