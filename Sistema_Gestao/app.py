
import tkinter as tk


def main():
    janela = tk.Tk()
    janela.title("Sistema de Gestão")
    janela.geometry("600x400")

    titulo = tk.Label(
        janela,
        text="Sistema de Gestão",
        font=("Arial", 20)
    )
    titulo.pack(pady=30)

    mensagem = tk.Label(
        janela,
        text="Bem-vindo ao nosso sistema!"
    )
    mensagem.pack()

    janela.mainloop()


if __name__ == "__main__":
    main()
