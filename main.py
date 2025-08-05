import threading
import time
import customtkinter as ctk
import mouse

on = False
delay = 100

def click_loop():
    global on
    while on:
        mouse.click()
        time.sleep(delay / 1000)
        print('Click')

def button_iniciar():
    global on, delay
    print("Iniciado")
    on = True
    try:
        delay = int(input_ms.get())
    except:
        delay = 100
    threading.Thread(target=click_loop, daemon=True).start()

def button_stop():
    global on
    print('Finalizado')
    on = False

# Aparência da janela
ctk.set_appearance_mode('dark')

# Criação da janela
app = ctk.CTk()
app.title('PafuAutoclicker')
app.geometry('300x300')

# Criação de campos
campo_ms = ctk.CTkLabel(app, text='Delay entre cliques em milissegundos:')
campo_ms.pack(pady=10)

input_ms = ctk.CTkEntry(app, placeholder_text='100 ms')
input_ms.pack(pady=10)

button_start = ctk.CTkButton(app, text='Iniciar', command=button_iniciar)
button_start.pack(padx=20, pady=20)

button_stop = ctk.CTkButton(app, text='Parar', command=button_stop)
button_stop.pack(padx=20, pady=20)

# Rodar programa
app.mainloop()
