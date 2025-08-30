import tkinter as tk
import pygame
import os

# === Inisialisasi Audio ===
pygame.mixer.init()

def play_backsound(file, loop=True):
    """Mainkan backsound utama (pakai mixer.music)"""
    if file and os.path.exists(file):
        try:
            pygame.mixer.music.load(file)
            pygame.mixer.music.play(-1 if loop else 0)
            print(f"[OK] Backsound main: {file}")
        except Exception as e:
            print(f"[ERROR] Tidak bisa memutar backsound: {e}")
    else:
        print(f"[WARNING] Backsound tidak ditemukan: {file}")

def stop_backsound_fadeout(ms=2000):
    """Fade out backsound"""
    try:
        pygame.mixer.music.fadeout(ms)
        print("[OK] Fade out backsound")
    except:
        pass

def play_effect(file):
    """Mainkan sound effect sekali (tidak mengganggu backsound)"""
    if file and os.path.exists(file):
        try:
            sound = pygame.mixer.Sound(file)
            sound.play()
            print(f"[OK] Efek main: {file}")
        except Exception as e:
            print(f"[ERROR] Tidak bisa memutar effect {file}: {e}")
    else:
        print(f"[WARNING] Efek tidak ditemukan: {file}")

# === Efek Typewriter ===
def type_writer(label, text, delay=50, on_done=None):
    def inner_type(i=0):
        if i < len(text):
            label.config(text=label.cget("text") + text[i])
            label.after(delay, inner_type, i + 1)
        elif on_done:
            on_done()
    inner_type()

# === Loading Bar Animasi ===
def loading_bar(label, on_done):
    total = 25
    def update(i=0):
        if i <= total:
            bar = "■" * i + "□" * (total - i)
            percent = i * 4
            label.config(text=f"> Loading modules: \n[{bar}] {percent}%")
            label.after(100, update, i + 1)
        else:
            label.after(500, on_done)

    play_effect("loadingbar.mp3")
    update()

# === Fade out layar hitam ===
def fade_out_screen(step=0):
    alpha = step / 20
    overlay.place(relx=0, rely=0, relwidth=1, relheight=1)
    overlay.config(bg="black")
    # Fade out label text color (dari lime ke hitam)
    fade = int(255 * (1 - alpha))
    label.config(fg=f"#{fade:02x}ff{fade:02x}")  # dari lime ke hitam

    if step < 20:
        root.after(100, fade_out_screen, step + 1)
    else:
        stop_backsound_fadeout(2000)
        root.after(2500, root.destroy)

# === Tampilkan pesan satu per satu ===
def show_messages(index=0):
    if index < len(messages):
        label.config(text="")

        if index == 1:  
            loading_bar(label, lambda: show_messages(index + 1))
        else:
            if sounds[index]:
                play_effect(sounds[index])  

            type_writer(
                label,
                messages[index],
                delay=90,
                on_done=lambda: label.after(1000, show_messages, index + 1)
            )
    else:
        root.after(2000, fade_out_screen)

# === Tombol Play ditekan ===
def start_program():
    button.destroy()  
    root.configure(bg="black")
    play_backsound("backsound.wav", loop=True)  
    show_messages()

# === Output Messages ===
messages = [
    "> System booting...\n",
    "",  
    "> Connecting to network...\n",
    "> Program started...\n",
    "> Hello Gadjah Mada Muda TRPL\n",
    "> Welcome to Software Engineering\n",
    "> Explore the World of TRPL\n",
    "S E R I E S    2 0 2 5\n",
    "🔧 Be the Spark Leave a Mark 🔧\n",
    "[ S Y S T E M   A C T I V E ]\n"
]

# === Sound per Message (efek pendek) ===
sounds = [
    "systemBooting.mp3",
    "",   
    "connectingToNetwork.mp3",
    "programStarted.mp3",
    "hello.mp3",
    "welcome.mp3",
    "explore.mp3",
    "series.mp3",
    "beTheSpark.mp3",
    "system.mp3"
]

# === GUI Setup ===
root = tk.Tk()
root.title("TRPL Days 2025")
root.attributes("-fullscreen", True)  
root.configure(bg="black")

root.bind("<Escape>", lambda e: root.attributes("-fullscreen", False))

label_frame = tk.Frame(root, bg="black")
label_frame.pack(expand=True)

label = tk.Label(
    label_frame,
    text="",
    font=("Consolas", 43),
    fg="lime",
    bg="black",
    justify="center",
    wraplength=1225
)
label.pack()

overlay = tk.Frame(root)

button = tk.Button(
    root,
    text="▶",
    command=start_program,   
    font=("Consolas", 300),
    fg="lime",
    bg="black",
    activebackground="black",
    activeforeground="lime",
    borderwidth=0,
    highlightthickness=0
)
button.place(relx=0.5, rely=0.5, anchor="center")

root.mainloop()
