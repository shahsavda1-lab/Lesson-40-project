import tkinter as tk

def convert():
    try:
        inches = float(entry.get())
        cm = inches * 2.54
        result_label.config(text=f"{cm:.2f} cm")
    except ValueError:
        result_label.config(text="Invalid input")

root = tk.Tk()
root.title("Length Converter")

label = tk.Label(root, text="Enter length in inches:")
label.pack()

entry = tk.Entry(root)
entry.pack()

convert_button = tk.Button(root, text="Convert", command=convert)
convert_button.pack()

result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()