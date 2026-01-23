import tkinter as tk
from time import strftime

class DigitalClock:
    def __init__(self, root):
        self.root = root
        self.root.title("Digital Clock")
        self.root.geometry("500x250")
        self.root.resizable(False, False)
        self.root.configure(bg='#1a1a2e')
        
        # Time label
        self.time_label = tk.Label(root, font=('DS-Digital', 60, 'bold'),
                                   bg='#1a1a2e', fg='#00ff41',
                                   relief=tk.FLAT)
        self.time_label.pack(expand=True, pady=20)
        
        # Date label
        self.date_label = tk.Label(root, font=('Arial', 18),
                                   bg='#1a1a2e', fg='#16c784')
        self.date_label.pack()
        
        # Day label
        self.day_label = tk.Label(root, font=('Arial', 16),
                                  bg='#1a1a2e', fg='#a0a0a0')
        self.day_label.pack(pady=5)
        
        # Button frame
        btn_frame = tk.Frame(root, bg='#1a1a2e')
        btn_frame.pack(pady=15)
        
        self.format_24 = True
        self.format_btn = tk.Button(btn_frame, text="12-Hour Format",
                                    font=('Arial', 10), bg='#0f3460',
                                    fg='white', command=self.toggle_format,
                                    relief=tk.RAISED, bd=2, padx=10)
        self.format_btn.pack(side=tk.LEFT, padx=5)
        
        self.color_btn = tk.Button(btn_frame, text="Change Color",
                                   font=('Arial', 10), bg='#0f3460',
                                   fg='white', command=self.change_color,
                                   relief=tk.RAISED, bd=2, padx=10)
        self.color_btn.pack(side=tk.LEFT, padx=5)
        
        self.colors = ['#00ff41', '#ff006e', '#00d9ff', '#ffbe0b', '#ff5733']
        self.color_index = 0
        
        self.update_time()
    
    def update_time(self):
        if self.format_24:
            time_format = '%H:%M:%S'
        else:
            time_format = '%I:%M:%S %p'
        
        time_string = strftime(time_format)
        date_string = strftime('%B %d, %Y')
        day_string = strftime('%A')
        
        self.time_label.config(text=time_string)
        self.date_label.config(text=date_string)
        self.day_label.config(text=day_string)
        
        self.root.after(1000, self.update_time)
    
    def toggle_format(self):
        self.format_24 = not self.format_24
        if self.format_24:
            self.format_btn.config(text="12-Hour Format")
        else:
            self.format_btn.config(text="24-Hour Format")
    
    def change_color(self):
        self.color_index = (self.color_index + 1) % len(self.colors)
        new_color = self.colors[self.color_index]
        self.time_label.config(fg=new_color)

if __name__ == "__main__":
    root = tk.Tk()
    clock = DigitalClock(root)
    root.mainloop()
