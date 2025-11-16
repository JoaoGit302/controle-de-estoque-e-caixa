import tkinter as tk
from tkinter import ttk, messagebox
from src.services import usuarios_service
from src.gui._tema import aplicar_tema

def abrir_tela_usuarios():
    janela = tk.Toplevel()
    janela.title("Gerenciamento de Usuários")
    janela.geometry("500x400")
    aplicar_tema(janela)
    
    # Campos de entrada
    tk.Label(janela, text="Nome:").pack()
    entry_nome = tk.Entry(janela)
    entry_nome.pack()

    tk.Label(janela, text="Usuário:").pack()
    entry_usuario = tk.Entry(janela)
    entry_usuario.pack()

    tk.Label(janela, text="Senha:").pack()
    entry_senha = tk.Entry(janela, show="*")
    entry_senha.pack()

    tk.Label(janela, text="Cargo:").pack()
    cargo_var = tk.StringVar()
    cargo_box = ttk.Combobox(janela, textvariable=cargo_var, values=["Administrador", "Funcionário"])
    cargo_box.current(1)
    cargo_box.pack()

    # Funções internas
    def cadastrar():
        nome = entry_nome.get()
        usuario = entry_usuario.get()
        senha = entry_senha.get()
        cargo = cargo_var.get()

        if not nome or not usuario or not senha:
            messagebox.showwarning("Atenção", "Preencha todos os campos.")
            return

        try:
            usuarios_service.cadastrar_usuario(nome, usuario, senha, cargo)
            messagebox.showinfo("Sucesso", "Usuário cadastrado com sucesso!")
            atualizar_lista()
        except Exception as e:
            messagebox.showerror("Erro", f"Não foi possível cadastrar: {e}")

    def excluir():
        item = tabela.focus()
        if not item:
            messagebox.showwarning("Atenção", "Selecione um usuário para excluir.")
            return

        usuario = tabela.item(item)['values'][1]
        resposta = messagebox.askyesno("Confirmação", f"Tem certeza que deseja excluir o usuário '{usuario}'?")
        if resposta:
            conn = usuarios_service.conectar()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM usuarios WHERE usuario = ?", (usuario,))
            conn.commit()
            conn.close()
            messagebox.showinfo("Sucesso", "Usuário excluído com sucesso!")
            atualizar_lista()

    def atualizar_lista():
        for linha in tabela.get_children():
            tabela.delete(linha)

        conn = usuarios_service.conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT nome, usuario, cargo FROM usuarios")
        usuarios = cursor.fetchall()
        conn.close()

        for u in usuarios:
            tabela.insert("", "end", values=u)

    # Botões
    tk.Button(janela, text="Cadastrar Usuário", command=cadastrar).pack(pady=5)
    tk.Button(janela, text="Excluir Selecionado", command=excluir).pack(pady=5)

    # Tabela
    colunas = ("Nome", "Usuário", "Cargo")
    tabela = ttk.Treeview(janela, columns=colunas, show="headings")
    for col in colunas:
        tabela.heading(col, text=col)
        tabela.column(col, width=150)
    tabela.pack(expand=True, fill="both", pady=10)

    atualizar_lista()
