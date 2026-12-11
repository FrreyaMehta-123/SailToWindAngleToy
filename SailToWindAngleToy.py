import tkinter as tk
import math


class SailToWindAngleToy(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sail-to-Wind Angle Toy [Python Tkinter]")
        self.geometry("840x520")
        self.configure(bg="#F0F4F8")
        self.resizable(False, False)

        self.sail_angle = tk.IntVar(value=45)  # degrees

        self._build_ui()
        self._redraw_canvas()

    def _build_ui(self):
        header = tk.Frame(self, bg="#F0F4F8")
        header.pack(fill=tk.X, padx=24, pady=(20, 10))

        tk.Label(header, text="Sail-to-Wind Angle Toy Lab",
                 font=("Segoe UI", 16, "bold"), fg="#1E293B", bg="#F0F4F8").pack(anchor="w")
        tk.Label(header,
                 text="Rotate the sail angle relative to incoming wind to optimize lift and thrust.",
                 font=("Segoe UI", 10), fg="#64748B", bg="#F0F4F8").pack(anchor="w")

        workspace = tk.Frame(self, bg="#F0F4F8")
        workspace.pack(fill=tk.BOTH, expand=True, padx=24, pady=(0, 10))

        container = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1)
        container.pack(side=tk.LEFT, padx=(0, 16), pady=10)

        self.canvas = tk.Canvas(container, width=440, height=360, bg="#FFFFFF", highlightthickness=0)
        self.canvas.pack(padx=12, pady=12)

        right_panel = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1, width=300)
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, pady=10)
        right_panel.pack_propagate(False)

        tk.Label(right_panel, text="Sail Controls",
                 font=("Segoe UI", 11, "bold"), fg="#1E293B", bg="white").pack(anchor="w", padx=16, pady=16)

        slider_box = tk.Frame(right_panel, bg="#F8FAFC", relief=tk.SOLID, bd=1, padx=12, pady=12)
        slider_box.pack(fill=tk.X, padx=16, pady=(0, 16))

        tk.Label(slider_box, text="Sail Trim Angle (Degrees):",
                 font=("Segoe UI", 9, "bold"), fg="#475569", bg="#F8FAFC").pack(anchor="w", pady=(0, 4))
        tk.Scale(slider_box, from_=0, to=90, orient=tk.HORIZONTAL,
                 variable=self.sail_angle,
                 command=lambda _: self._redraw_canvas(),
                 bg="#F8FAFC", font=("Segoe UI", 9)).pack(fill=tk.X)

        self.status_lbl = tk.Label(right_panel, text="Status: Optimal trim.",
                                   font=("Segoe UI", 9, "bold"), fg="#10B981", bg="white",
                                   wraplength=260, justify="left")
        self.status_lbl.pack(anchor="w", padx=16, pady=10)

    def _redraw_canvas(self):
        c = self.canvas
        c.delete("all")

        angle = self.sail_angle.get()

        # Draw Wind Indicator Arrow at Top-Left
        c.create_line(60, 50, 60, 110, fill="#3B82F6", width=4, arrow=tk.LAST)
        c.create_text(60, 35, text="Wind Direction",
                      font=("Segoe UI", 9, "bold"), fill="#3B82F6")

        # Draw Boat at center
        bx, by = 220, 220
        c.create_polygon(bx - 30, by + 40, bx + 30, by + 40, bx, by - 60,
                         fill="#CBD5E1", outline="#475569", width=2)

        # Draw Sail
        rad = math.radians(angle)
        sx = bx + int(60 * math.sin(rad))
        sy = by - int(60 * math.cos(rad))
        c.create_line(bx, by, sx, sy, fill="#EF4444", width=6)

        if 30 <= angle <= 60:
            self.status_lbl.config(
                text=f"Sail Angle: {angle}°\nOptimal aerodynamic lift generated.", fg="#10B981")
        else:
            self.status_lbl.config(
                text=f"Sail Angle: {angle}°\nSub-optimal trim (Luffing or stalling).", fg="#F59E0B")


if __name__ == "__main__":
    SailToWindAngleToy().mainloop()
