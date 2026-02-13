import tkinter as tk
from tkinter import messagebox, font
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt 
def calculate_timings():
    try:
        n = int(entry_north.get())
        s = int(entry_south.get())
        e = int(entry_east.get())
        w = int(entry_west.get())

        total = n + s + e + w
        if total == 0:
            messagebox.showwarning("No Vehicles", "Please enter at least one vehicle.")
            return

        base_time = 60  # Total cycle time
        north_time = (n / total) * base_time
        south_time = (s / total) * base_time
        east_time = (e / total) * base_time
        west_time = (w / total) * base_time

        # Update result text
        result_text.set(
            f"🚥 Optimal Green Light Duration:\n"
            f"🧭 North: {north_time:.1f} seconds\n"
            f"🧭 South: {south_time:.1f} seconds\n"
            f"🧭 East : {east_time:.1f} seconds\n"
            f"🧭 West : {west_time:.1f} seconds"
        )

        # Plot pie chart
        draw_pie_chart([north_time, south_time, east_time, west_time])

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid integers.")

def draw_pie_chart(durations):
    labels = ['North', 'South', 'East', 'West']
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728']

    # Clear previous chart
    for widget in chart_frame.winfo_children():
        widget.destroy()

    fig, ax = plt.subplots(figsize=(4, 4), dpi=100)
    ax.pie(durations, labels=labels, autopct='%1.1f%%', colors=colors, startangle=90)
    ax.set_title('Green Light Time Distribution')

    canvas = FigureCanvasTkAgg(fig, master=chart_frame)
    canvas.draw()
    canvas.get_tk_widget().pack()

# Main window
root = tk.Tk()
root.title("🚦 Traffic Flow Optimizer")
root.configure(bg="#f0f8ff")

# Custom fonts
title_font = font.Font(family="Helvetica", size=16, weight="bold")
label_font = font.Font(family="Helvetica", size=12)
result_font = font.Font(family="Courier", size=12)

# Title
tk.Label(root, text="Traffic Flow Optimization System", bg="#f0f8ff", fg="#1e90ff", font=title_font).grid(row=0, column=0, columnspan=2, pady=15)

# Input Labels & Entries
labels = ["North", "South", "East", "West"]
entries = []

for i, direction in enumerate(labels):
    tk.Label(root, text=f"{direction} Vehicles:", bg="#f0f8ff", fg="#333366", font=label_font).grid(row=i+1, column=0, sticky="e", padx=10, pady=5)
    entry = tk.Entry(root, font=label_font)
    entry.grid(row=i+1, column=1, pady=5, padx=5)
    entries.append(entry)

entry_north, entry_south, entry_east, entry_west = entries

# Calculate Button
tk.Button(root, text="Calculate Timings", command=calculate_timings, bg="#4CAF50", fg="white", font=label_font, padx=10, pady=5).grid(row=5, column=0, columnspan=2, pady=15)

# Result Display
result_text = tk.StringVar()
tk.Label(root, textvariable=result_text, bg="#f0f8ff", fg="#006400", font=result_font, justify="left").grid(row=6, column=0, columnspan=2, pady=10, padx=10)

# Chart Display Frame
chart_frame = tk.Frame(root, bg="#f0f8ff")
chart_frame.grid(row=7, column=0, columnspan=2, pady=10)

root.mainloop()
