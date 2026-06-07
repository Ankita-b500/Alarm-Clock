import customtkinter as ctk
import pygame
import datetime
import threading
import time
from PIL import Image

# Initialize Pygame Mixer
pygame.mixer.init()

class AlarmApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Smart Alarm clock")
        self.geometry("400x450")
        ctk.set_appearance_mode("dark")

        # 1. Load Background Image
        # Ensure your file is named exactly 'bg_image.jpg'
        try:
            self.bg_image = ctk.CTkImage(light_image=Image.open("bg_image.jpg"),
                                         dark_image=Image.open("bg_image.jpg"),
                                         size=(400, 450))
            self.bg_label = ctk.CTkLabel(self, image=self.bg_image, text="")
            self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except:
            print("Background image not found. Using dark theme color.")

        # 2. UI Elements
        self.label = ctk.CTkLabel(self, text="Set Your Alarm", font=("Arial", 22, "bold"), fg_color="transparent")
        self.label.pack(pady=30)

        self.purpose_entry = ctk.CTkEntry(self, placeholder_text="Alarm Purpose (e.g., Dance)")
        self.purpose_entry.pack(pady=10, padx=40, fill="x")

        self.time_entry = ctk.CTkEntry(self, placeholder_text="Time (HH:MM:SS)")
        self.time_entry.pack(pady=10, padx=40, fill="x")

        self.tone_menu = ctk.CTkOptionMenu(self, values=["alarm_beep.mp3", "alarm_soft.mp3", "oppo_delight.mp3"])
        self.tone_menu.pack(pady=10)

        self.set_btn = ctk.CTkButton(self, text="Set Alarm", command=self.start_alarm_thread, fg_color="#4f46e5")
        self.set_btn.pack(pady=20)

    def start_alarm_thread(self):
        threading.Thread(target=self.monitor_alarm, args=(self.time_entry.get(), self.purpose_entry.get(), self.tone_menu.get()), daemon=True).start()
        print(f"Alarm set for {self.time_entry.get()}")

    def monitor_alarm(self, target_time, purpose, tone):
        while True:
            if datetime.datetime.now().strftime("%H:%M:%S") == target_time:
                self.trigger_alert(purpose, tone)
                break
            time.sleep(1)

    def trigger_alert(self, purpose, tone):
        pygame.mixer.music.load(tone)
        pygame.mixer.music.play(-1) # Loop sound
        
        # Simple popup alert
        from tkinter import messagebox
        if messagebox.askyesno("ALARM RINGING!", f"{purpose.upper()}!\n\nSnooze 5 mins?"):
            pygame.mixer.music.stop()
            time.sleep(300) # Snooze
            self.trigger_alert(purpose, tone)
        else:
            pygame.mixer.music.stop()

if __name__ == "__main__":
    app = AlarmApp()
    app.mainloop()