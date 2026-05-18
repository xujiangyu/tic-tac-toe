import tkinter as tk

class TicTacToe(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Tic-Tac-Toe Game")
        self.geometry("300x300")
        
        self.current_player = "X"
        self.board = [[None for _ in range(3)] for _ in range(3)]

        for i in range(3):
            for j in range(3):
                button = tk.Button(self, text="", font=("Arial", 20), height=2, width=4,
                                   command=lambda r=i, c=j: self.make_move(r, c))
                button.grid(row=i, column=j)
                self.board[i][j] = button

    def make_move(self, row, col):
        button = self.board[row][col]
        if button["text"] == "":
            button["text"] = self.current_player
            if self.check_winner():
                self.disable_board()
                tk.Label(self, text=f"Player {self.current_player} wins!", font=("Arial", 14)).grid(row=3, column=0, columnspan=3)
            else:
                self.current_player = "O" if self.current_player == "X" else "X"

    def check_winner(self):
        for i in range(3):
            if self.board[i][0]["text"] == self.board[i][1]["text"] == self.board[i][2]["text"] != "":
                return True
            if self.board[0][i]["text"] == self.board[1][i]["text"] == self.board[2][i]["text"] != "":
                return True

        if self.board[0][0]["text"] == self.board[1][1]["text"] == self.board[2][2]["text"] != "":
            return True
        if self.board[0][2]["text"] == self.board[1][1]["text"] == self.board[2][0]["text"] != "":
            return True

        return False

    def disable_board(self):
        for i in range(3):
            for j in range(3):
                self.board[i][j]["state"] = "disabled"

if __name__ == "__main__":
    app = TicTacToe()
    app.mainloop()