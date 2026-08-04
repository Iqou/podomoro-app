import time
import customtkinter as ctkinter

class App(ctkinter.CTk):

    def __init__(self):
        super().__init__()
        self.title("Pomodoro")
        self.geometry("400x150")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.duration = 15 # in seconds
        self.remaining = self.duration
        self.end_time = None
        self.running = False
        self.time_job = None

        self.checkbox_frame = ctkinter.CTkFrame(self)
        self.checkbox_frame.grid(row=0, column=0, padx=10, pady=(10, 0))
        self.TimeLabel = ctkinter.CTkLabel(self.checkbox_frame, text=self.format_time(self.remaining), font=("Arial", 64))
        self.TimeLabel.grid(row= 0, column=0, padx=20, pady=10)

        self.button = ctkinter.CTkButton(self, text="Start Pomodoro", command = self.start_button)
        self.button.grid(row= 1, column=0, padx= 20, pady= 20, sticky="nsew")

    def format_time(self, total_seconds):
        minutes, seconds = divmod(total_seconds, 60)
        return f"{minutes:02.0f}:{seconds:02.0f}"

    def start_button(self):
        if self.running:
            self.pause()
        else:
            self.start()

    def start(self):
        if self.running:
            return
        self.running = True
        self.button.configure(text="Pause")
        self.end_time = time.monotonic() + self.remaining
        self.timer()

    def pause(self):
        self.running = False
        self.button.configure(text="Start")
        if self.time_job is not None:
            self.after_cancel(self.time_job)
            self.time_job = None
        self.remaining = max(0, self.end_time - time.monotonic())

    def timer(self):
        if not self.running:
            return
        remaining = max(0, self.end_time - time.monotonic())
        self.TimeLabel.configure(text=self.format_time(remaining))
        if remaining > 0:
            self.time_job = self.after(200, self.timer)
        else:
            self.on_timer_done()

    def on_timer_done(self):
        self.running = False
        self.time_job = None
        self.remaining = self.duration
        self.TimeLabel.configure(text="Time's up!")
        self.button.configure(text="Start")

    def update_label(self):
        self.TimeLabel.configure(text=self.format_time(self.remaining))

        


app = App()
app.mainloop()