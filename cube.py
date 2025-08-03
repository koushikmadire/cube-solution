import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

FACE_ORDER = ["U", "R", "F", "D", "L", "B"]
COLOR_OPTIONS = ["white", "yellow", "red", "orange", "green", "blue"]
COLOR_SHORT = {"white": "W", "yellow": "Y", "red": "R", "orange": "O", "green": "G", "blue": "B"}

class FaceEntryDialog(tk.Toplevel):
    def __init__(self, master, face_name, cube_size):
        super().__init__(master)
        self.title(f"Enter colors for face: {face_name}")
        self.cube_size = cube_size
        self.grid_values = []
        self.success = False

        f = ttk.Frame(self)
        f.pack(padx=10, pady=10)
        for r in range(cube_size):
            row = []
            for c in range(cube_size):
                var = tk.StringVar(value=COLOR_OPTIONS[0])
                opt = ttk.OptionMenu(f, var, COLOR_OPTIONS[0], *COLOR_OPTIONS)
                opt.grid(row=r, column=c)
                row.append(var)
            self.grid_values.append(row)

        btn_ok = ttk.Button(self, text="OK", command=self.ok)
        btn_ok.pack(pady=5)
        btn_cancel = ttk.Button(self, text="Cancel", command=self.cancel)
        btn_cancel.pack()

    def ok(self):
        self.values = [
            [self.grid_values[r][c].get() for c in range(self.cube_size)]
            for r in range(self.cube_size)
        ]
        self.success = True
        self.destroy()

    def cancel(self):
        self.success = False
        self.destroy()

class CubeSolverApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Rubik's Cube Solver")

        self.cube_size = None
        self.face_inputs = []
        self.steps = []

        self.btn_scramble = tk.Button(master, text="Scramble", command=self.scramble)
        self.btn_reset = tk.Button(master, text="Reset", command=self.reset)
        self.btn_steps = tk.Button(master, text="Steps", command=self.show_steps)
        self.btn_enter_faces = tk.Button(master, text="Enter Faces", command=self.enter_faces)
        self.btn_quit = tk.Button(master, text="Quit", command=master.quit)

        self.btn_scramble.pack(pady=6)
        self.btn_reset.pack(pady=6)
        self.btn_steps.pack(pady=6)
        self.btn_enter_faces.pack(pady=6)
        self.btn_quit.pack(pady=6)

        self.label = tk.Label(master, text="Welcome! Choose Cube Size.")
        self.label.pack(pady=14)

        self.ask_cube_size()

    def ask_cube_size(self):
        self.cube_size = simpledialog.askinteger(
            "Cube Size", "Enter cube size (2, 3, or 4):", minvalue=2, maxvalue=4)
        if self.cube_size not in [2, 3, 4]:
            messagebox.showerror("Error", "Only 2x2, 3x3, and 4x4 supported")
            self.master.destroy()

    def scramble(self):
        messagebox.showinfo("Scramble", "Please manually scramble your cube and use 'Enter Faces' to input state.")

    def reset(self):
        self.face_inputs = []
        self.label.config(text="Cube reset. Click 'Enter Faces' to start new entry.")
        self.steps = []

    def show_steps(self):
        if not self.steps:
            messagebox.showinfo("Steps", "No solution calculated yet. Enter all 6 faces first!")
        else:
            steps_str = "\n\n".join(self.steps)
            messagebox.showinfo("Solution Steps", steps_str)

    def enter_faces(self):
        self.face_inputs = []
        for face in FACE_ORDER:
            dlg = FaceEntryDialog(self.master, face, self.cube_size)
            self.master.wait_window(dlg)
            if not getattr(dlg, 'success', False):
                self.label.config(text="Entry cancelled.")
                return
            self.face_inputs.append(dlg.values)
        self.process_cube()

    def process_cube(self):
        # Now outputting the classic Layer-by-Layer (LBL) formulas for 3x3

        if self.cube_size == 2:
            self.steps = [
                "R' D' R D (Repeat until corner is solved) - Insert 2x2 corners",
                "R U R' U R U2 R' - 2x2 scramble step sample"
            ]
            self.label.config(text="Sample 2x2 solution ready! Press 'Steps'.")
        elif self.cube_size == 3:
            self.steps = [
                "Step 1 - White Cross: Solve white edges intuitively (no fixed formula).",
                "Step 2 - First Layer Corners:\n  R' D' R D (Repeat until corner is solved)",
                "Step 3 - Second Layer Edges:\n  Edge to right: U R U' R' U' F' U F\n  Edge to left: U' L' U L U F U' F'",
                "Step 4 - Yellow Cross on Top:\n  F R U R' U' F' (Repeat until yellow cross formed)",
                "Step 5 - Orient Yellow Edges:\n  R U R' U R U2 R' U (Swap yellow edges)",
                "Step 6 - Position Yellow Corners:\n  U R U' L' U R' U' L (Cycle corners)",
                "Step 7 - Orient Yellow Corners:\n  R' D' R D (Repeat until that corner is oriented), rotate U, repeat for all corners"
            ]
            self.label.config(text="Sample 3x3 solution ready! Press 'Steps'.")
        elif self.cube_size == 4:
            self.steps = [
                "Step 1 - Solve centers",
                "Step 2 - Pair edges",
                "Step 3 - Solve like 3x3",
                "Step 4 - Handle 4x4 parity algorithms (special cases)",
                "Refer to advanced 4x4 tutorials for exact algorithms"
            ]
            self.label.config(text="Sample 4x4 steps ready! Press 'Steps'.")
        else:
            self.steps = ["Unsupported cube size."]
            self.label.config(text="Error.")

if __name__ == '__main__':
    root = tk.Tk()
    app = CubeSolverApp(root)
    root.mainloop()
