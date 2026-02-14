import tkinter as tk
from tkinter import messagebox
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

lnspace_f = 20

root = tk.Tk()
root.title("Построение графика")
root.geometry("800x600")

label = tk.Label(root, text="Введите функцию от x:")
label.pack(pady=5)

entry = tk.Entry(root, width=50)
entry.pack(pady=5)

lnspace = tk.Label(root, text="Введите размах поля графика (по умолчанию 15):")
lnspace.pack(pady=5)

lnspace_get = tk.Entry(root, width=50)
lnspace_get.pack(pady=5)

canvas_frame = tk.Frame(root)
canvas_frame.pack(fill="both", expand=True)

figure_canvas = None

def plot_graph():
    global figure_canvas

    expr = entry.get()
    lnspace_f = lnspace_get.get()
    if lnspace_f == '':
        lnspace_f = 15

    x = np.linspace(-int(lnspace_f), int(lnspace_f), 1000)
    allowed = {
        "x": x,
        "sin": np.sin,
        "cos": np.cos,
        "tan": np.tan,
        "exp": np.exp,
        "log": np.log,
        "sqrt": np.sqrt,
        "pi": np.pi,
        "e": np.e
    }

    try:
        y = eval(expr, {"__builtins__": None}, allowed)

        fig = plt.Figure(figsize=(6, 4), dpi=100)
        ax = fig.add_subplot(111)
        ax.plot(x, y)
        ax.grid()
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_title(f"y = {expr}")

        if figure_canvas:
            figure_canvas.get_tk_widget().destroy()

        figure_canvas = FigureCanvasTkAgg(fig, master=canvas_frame)
        figure_canvas.draw()
        figure_canvas.get_tk_widget().pack(fill="both", expand=True)

    except Exception as e:
        messagebox.showerror("Ошибка", f"Ошибка в выражении:\n{e}")


button_frame = tk.Frame(root)
button_frame.pack(pady=5)

ok_button = tk.Button(button_frame, text="OK", command=plot_graph)
ok_button.pack(side="left", padx=5)

exit_button = tk.Button(button_frame, text="Выход", command=root.destroy)
exit_button.pack(side="left", padx=5)

root.mainloop()
