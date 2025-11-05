import tkinter

janela = tkinter.Tk()
# Título da janela
janela.title("Minha 1° janela")
# tamanho da janela
janela.geometry("300x200")
# Criar rótulo
rotulo = tkinter.Label(janela, text = "Olá mundo")

rotulo.pack()
# Criando um botão
botao = tkinter.Button(janela, text = "Aperte Aqui!")
botao.pack()
# Manter a janela aberta até o usuário fechar
janela.mainloop()