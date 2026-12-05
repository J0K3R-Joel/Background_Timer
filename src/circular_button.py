import tkinter as tk

import tkinter as tk

class CircleButton(tk.Canvas):

    def __init__(self, parent, diameter, command, text, bg, hover_bg, active_bg, fg, font=("Arial", 12, "bold"), canvas_bg=None, **kwargs):
        if canvas_bg is None:
            try:
                canvas_bg = parent.cget("fg_color")
                if isinstance(canvas_bg, tuple):
                    canvas_bg = canvas_bg[0]
                if canvas_bg == "transparent":
                    canvas_bg = parent.master.cget("fg_color")
                    if isinstance(canvas_bg, tuple):
                        canvas_bg = canvas_bg[0]
            except Exception:
                canvas_bg = parent.cget("bg")
        super().__init__(parent, width=diameter, height=diameter, bg=canvas_bg, highlightthickness=0, **kwargs)

        self.command = command
        self.bg = bg
        self.hover_bg = hover_bg
        self.active_bg = active_bg

        self.circle = self.create_oval(2, 2, diameter - 2, diameter - 2, fill=self.bg, outline="")

        self.label = self.create_text(diameter / 2, diameter / 2, text=text, fill=fg, font=font)

        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<ButtonPress-1>", self._on_press)
        self.bind("<ButtonRelease-1>", self._on_release)


    def set_text(self, text):
        self.itemconfig(self.label, text=str(text))


    def set_diameter(self, diameter):
        self.configure(width=diameter, height=diameter)
        self.coords(self.circle, 2, 2, diameter - 2, diameter - 2)
        self.coords(self.label, diameter / 2, diameter / 2)
        self.itemconfig(self.label, font=('Arial', max(10, diameter // 5), 'bold'))


    def _on_enter(self, event):
        self.itemconfig(self.circle, fill=self.hover_bg)
        self.config(cursor="hand2")


    def _on_leave(self, event):
        self.itemconfig(self.circle, fill=self.bg)
        self.config(cursor="")


    def _on_press(self, event):
        self.itemconfig(self.circle, fill=self.active_bg)


    def _on_release(self, event):
        self.itemconfig(self.circle, fill=self.hover_bg)
        if self.command:
            self.command()



# --- Example Usage ---
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Circular Button Example")
    root.geometry("300x300")
    root.configure(bg='red')

    def say_hello():
      print("Circular button clicked!")

    btn = CircleButton(root, diameter=100, text="Click Me", command=say_hello,  bg='#3b82f6', hover_bg="#2563eb", active_bg="#1d4ed8", fg="white")
    btn.pack(expand=True)

    root.mainloop()