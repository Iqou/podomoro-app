import customtkinter as ctkinter

class App(ctkinter.CTk):

    def __init__(self):
        super().__init__()
        self.title("Pomodoro")
        self.geometry("400x150")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.remaining = 25*60
        self.running = False
        self.time_job = None

        self.TimeLabel = ctkinter.CTkLabel(self, text=self.format_time(self.remaining), font=("Arial", 30))
        self.TimeLabel.grid(row= 0, column=0, padx=20, pady=10)

        self.button = ctkinter.CTkButton(self, text="Start Pomodoro", command = self.start_button)
        self.button.grid(row= 1, column=0, padx= 20, pady= 20, sticky="nsew")

    def format_time(self, total_seconds):
        minutes, seconds = divmod(total_seconds, 60)
        return f"{minutes:02d}:{seconds:02d}"

    def start_button(self):
        if self.running:
            self.running = False
            self.button.configure(text="Start")
            if self.time_job:
                self.after_cancel(self.time_job)
        else:
            self.running = True
            self.button.configure(text="Pause")
            self.timer()

    def on_timer_done(self):
        self.running = False
        self.TimeLabel.configure(text="Time's up!")
        self.button.configure(text="Start")

    def timer(self):
        self.update_label()

        if self.remaining <= 0:
            self.on_timer_done()
        elif self.running and self.remaining > 0:
            self.remaining -= 1
            self.time_job = self.after(1000, self.timer)

    def update_label(self):
        self.TimeLabel.configure(text=self.format_time(self.remaining))

        


app = App()
app.mainloop()