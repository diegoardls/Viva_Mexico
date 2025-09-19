import time
from datetime import datetime
import tkinter as tk

# Hora programada de la celebración
TARGET_YEAR = 2025
TARGET_MONTH = 9
TARGET_DAY = 19
TARGET_HOUR = 12
TARGET_MINUTE = 56

def show_animated_window():
    """
    Muestra la ventana con los tres colores de la bandera
    y texto animado parpadeante "¡Viva Mexico!".
    """
    root = tk.Tk()
    root.title("¡Celebración!")
    root.geometry("600x330")
    root.resizable(False, False)

    # Crear tres frames para los colores de la bandera
    frame_green = tk.Frame(root, bg="#006847", height=133)
    frame_white = tk.Frame(root, bg="#FFFFFF", height=134)
    frame_red   = tk.Frame(root, bg="#CE1126", height=133)

    frame_green.pack(fill="both")
    frame_white.pack(fill="both")
    frame_red.pack(fill="both")

    label = tk.Label(frame_white, text="¡Viva Mexico!", font=("Arial", 36, "bold"), fg="#006847", bg="#FFFFFF")
    label.pack(expand=True)

    def blink():
        current_color = label.cget("fg")
        new_color = "#CE1126" if current_color == "#006847" else "#006847"
        label.config(fg=new_color)
        root.after(500, blink)  #

    blink()
    root.mainloop()

def wait_for_target():
    """Revisa continuamente la hora hasta que llegue la fecha y hora programada."""
    print("Esperando la hora de la celebración...")
    while True:
        now = datetime.now()
        if (now.year == TARGET_YEAR and now.month == TARGET_MONTH and 
            now.day == TARGET_DAY and now.hour == TARGET_HOUR and 
            now.minute == TARGET_MINUTE):
            print("¡Hora de la celebración!")
            break
        time.sleep(10)  # Verifica cada 10 segundos

def main():
    wait_for_target()
    show_animated_window()

if __name__ == "__main__":
    main()
