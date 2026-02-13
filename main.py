import random
import time
import os

class Turtle:
    min_position = (0, 0)
    max_position = ()
    forbidden_position = []
    def __init__(self, position, identifier: int, is_chosen: bool):
        self.position = position
        self.identifier = identifier
        self.is_chosen = is_chosen

    def move(self, board):
        luck = random.randint(1, 100)
        x, y = self.position
        if luck <= 4:
            pass
        elif luck <= 12:
            y -= 1
        elif luck <= 20:
            x -= 1
        elif luck <= 60:
            x += 1
        else:
            y += 1
        if x >= self.max_position[0] or x < self.min_position[0] or y >= self.max_position[1] or y < self.min_position[1]:
            return self.position
        if not board.check_if_free((x, y)):
            return self.position
        self.position = (x, y)
        return self.position

    def has_finished(self, max_position):
        if self.position == (max_position[0] - 1, max_position[1] - 1):
            return True
        else:
            return False
class Board:
    def __init__(self, turtles, board_size):
        self.turtles = turtles
        self.board_size = board_size
        self.turtle_count = len(self.turtles)
        self.board_matrix = [[" " for _ in range(self.board_size[0])] for _ in range(self.board_size[1])]
    def __str__(self):
        mat_cellar = " "+ "-" * int(self.board_size[0]) + " "
        mat_string = mat_cellar + "\n"
        for i in range(len(self.board_matrix)):
            row = ""
            for j in range(len(self.board_matrix[i])):
                row += self.board_matrix[i][j]
            mat_string += f"|{row}|\n"
        mat_string += mat_cellar
        return mat_string
    def has_finished(self):
        for turtle in self.turtles:
            if not turtle.has_finished(self.board_size):
                return False
        return True
    def init_turtles(self):
        for turtle in self.turtles:
            while True:
                rx = random.randint(0, self.board_size[0] - 1)
                ry = random.randint(0, self.board_size[1] - 1)
                new_pos = (rx, ry)
                if new_pos == (0, 0) or rx + ry > min(self.board_size[0]-1, self.board_size[1]-1) or self.check_if_free(new_pos) == False:
                    continue
                else:
                    turtle.position = new_pos
                    break
        self.matrix()
    def matrix(self):
        for i in range(self.board_size[1]):
            for j in range(self.board_size[0]):
                for turtle in self.turtles:
                    if turtle.position[1] == i and turtle.position[0] == j:
                        self.board_matrix[i][j] = f"{turtle.identifier}"
                        break
                    else:
                        self.board_matrix[i][j] = " "
    def check_if_free(self, position):
        for turtle in self.turtles:
            if turtle.position == position:
                return False
        return True
def main():
    Turtle.max_position = (int(input("Enter the max x position: ")), int(input("Enter the max y position (best if same as x): ")))
    number_of_turtles = Turtle.max_position[1]*Turtle.max_position[0]//10
    print(f"Number of turtles: {number_of_turtles}")
    chosen_turtle = int(input(f"Which turtle do you choose, from 0 to {number_of_turtles-1}?"))
    list_of_turtles = []
    for i in range(number_of_turtles):
        if chosen_turtle != i:
            list_of_turtles.append(Turtle((0,0), i, False))
        else:
            list_of_turtles.append(Turtle((0,0), i, True))

    current_board = Board(list_of_turtles, Turtle.max_position)
    Board.init_turtles(current_board)
    print(current_board)
    is_winner_chosen = game(list_of_turtles, current_board)
    if is_winner_chosen == True:
        print("You won!")
    else:
        print("You lost!")
def game(list_of_turtles, current_board):
    while current_board.has_finished() == False:
        os.system("cls")
        for turtle in list_of_turtles:
            turtle.move(current_board)
            current_board.matrix()
            if turtle.has_finished(Turtle.max_position):
                print(current_board)
                return turtle.is_chosen
        print(current_board)
        time.sleep(1)
if __name__ == "__main__":
    main()