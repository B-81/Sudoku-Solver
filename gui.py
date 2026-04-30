import tkinter as tk
from tkinter import messagebox
from solver import solve
from generator import get_sample_board


class SudokuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Sudoku Solver")
        self.root.geometry("500x650")

        self.entries = []

        title = tk.Label(
            root,
            text="Smart Sudoku Solver",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=10)

        frame = tk.Frame(root)
        frame.pack()

        for row in range(9):
            row_entries = []

            for col in range(9):
                entry = tk.Entry(
                    frame,
                    width=3,
                    font=("Arial", 20),
                    justify="center"
                )

                padx = (3 if col % 3 == 0 else 1)
                pady = (3 if row % 3 == 0 else 1)

                entry.grid(row=row, column=col, padx=padx, pady=pady)

                row_entries.append(entry)

            self.entries.append(row_entries)

        button_frame = tk.Frame(root)
        button_frame.pack(pady=20)

        solve_btn = tk.Button(
            button_frame,
            text="Solve",
            font=("Arial", 14),
            width=10,
            command=self.solve_board
        )
        solve_btn.grid(row=0, column=0, padx=10)

        reset_btn = tk.Button(
            button_frame,
            text="Reset",
            font=("Arial", 14),
            width=10,
            command=self.reset_board
        )
        reset_btn.grid(row=0, column=1, padx=10)

        sample_btn = tk.Button(
            button_frame,
            text="Sample",
            font=("Arial", 14),
            width=10,
            command=self.load_sample
        )
        sample_btn.grid(row=0, column=2, padx=10)

    def get_board(self):
        board = []

        for row in range(9):
            current_row = []

            for col in range(9):
                value = self.entries[row][col].get()

                if value == "":
                    current_row.append(0)
                else:
                    try:
                        num = int(value)

                        if num < 1 or num > 9:
                            messagebox.showerror(
                                "Error",
                                "Numbers must be between 1 and 9"
                            )
                            return None

                        current_row.append(num)

                    except:
                        messagebox.showerror(
                            "Error",
                            "Invalid Input"
                        )
                        return None

            board.append(current_row)

        return board

    def display_board(self, board):
        for row in range(9):
            for col in range(9):
                self.entries[row][col].delete(0, tk.END)

                if board[row][col] != 0:
                    self.entries[row][col].insert(0, str(board[row][col]))

    def solve_board(self):
        board = self.get_board()

        if board is None:
            return

        if solve(board):
            self.display_board(board)
            messagebox.showinfo("Success", "Sudoku Solved")
        else:
            messagebox.showerror("Error", "No Solution Exists")

    def reset_board(self):
        for row in range(9):
            for col in range(9):
                self.entries[row][col].delete(0, tk.END)

    def load_sample(self):
        board = get_sample_board()
        self.display_board(board)


if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuGUI(root)
    root.mainloop()