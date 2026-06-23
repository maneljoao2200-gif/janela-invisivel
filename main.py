import tkinter as tk

# Cria a janela
janela = tk.Tk()
janela.geometry("500x400")

# Pinta o fundo de preto e diz que o preto fica invisível
janela.config(bg='black')
janela.wm_attributes('-transparentcolor', 'black')

# Remove as bordas da janela
janela.overrideredirect(True)

# Cria o texto verde flutuante
texto = tk.Label(janela, text="Texto Flutuante!", fg="lime", bg="black", font=("Arial", 30))
texto.pack(expand=True)

# Fecha a janela se você apertar a tecla ESC do teclado
janela.bind('<Escape>', lambda e: janela.destroy())

janela.mainloop()