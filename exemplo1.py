import tkinter as tk
from tkinter import ttk, messagebox

agenda_memoria = []
id_counter = 0 

def adicionar_contato(nome, telefone, email):
    """Adiciona um novo contato à lista 'agenda_memoria'."""
    global id_counter
    id_counter += 1
    novo_contato = {
        'id': id_counter,
        'nome': nome,
        'telefone': telefone,
        'email': email
    }
    agenda_memoria.append(novo_contato)

def pesquisar_contato(nome):
    """Retorna uma lista de contatos que correspondem ao nome."""
    resultados = []
    for item in agenda_memoria:
        if nome.lower() in item['nome'].lower():
            resultados.append(item)
    return resultados

def limpar_campos():
    """Limpa os campos de entrada do formulário."""
    entry_nome.delete(0, tk.END)
    entry_telefone.delete(0, tk.END)
    entry_email.delete(0, tk.END)

def atualizar_treeview(lista_contatos=None):
    """Atualiza a exibição da Treeview com os contatos."""
    
    for item in tree.get_children():
        tree.delete(item)
    
    lista_para_exibir = lista_contatos if lista_contatos is not None else agenda_memoria

    for contato in lista_para_exibir:
        tree.insert("", "end", values=(contato['id'], contato['nome'], contato['telefone'], contato['email']))

def gui_adicionar_contato():
    """Manipulador de evento para o botão 'Adicionar'."""
    nome = entry_nome.get().strip()
    telefone = entry_telefone.get().strip()
    email = entry_email.get().strip()

    if not nome:
        messagebox.showwarning("Entrada Inválida", "O campo 'Nome' é obrigatório.")
        return

    adicionar_contato(nome, telefone, email)

    messagebox.showinfo("Sucesso", f"Contato '{nome}' adicionado com sucesso!")
    limpar_campos()
    atualizar_treeview()

def gui_pesquisar_contato():
    """Manipulador para o botão 'Pesquisar'."""
    nome_pesquisa = entry_nome.get()
    if not nome_pesquisa:
        messagebox.showwarning("Entrada Inválida", "Por favor, insira um nome para pesquisar.")
        return
    
    resultados = pesquisar_contato(nome_pesquisa)
    
    if not resultados:
        messagebox.showinfo("Nenhum Resultado", f"Nenhum contato encontrado com o nome '{nome_pesquisa}'.")

    atualizar_treeview(resultados)

root = tk.Tk()
root.title("Minha Agenda de Contatos")
root.geometry("600x400")

frame_form = tk.Frame(root, padx=10, pady=10)
frame_form.pack(fill="x")

tk.Label(frame_form, text="Nome:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
entry_nome = tk.Entry(frame_form, width=40)
entry_nome.grid(row=0, column=1, sticky="w")

tk.Label(frame_form, text="Telefone:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
entry_telefone = tk.Entry(frame_form, width=40)
entry_telefone.grid(row=1, column=1, sticky="w")

tk.Label(frame_form, text="Email:").grid(row=2, column=0, sticky="w", padx=5, pady=5)
entry_email = tk.Entry(frame_form, width=40)
entry_email.grid(row=2, column=1, sticky="w")

frame_buttons = tk.Frame(root, pady=10)
frame_buttons.pack()

btn_adicionar = tk.Button(frame_buttons, text="Adicionar", width=10, command=gui_adicionar_contato)
btn_adicionar.grid(row=0, column=0, padx=5)

btn_pesquisar = tk.Button(frame_buttons, text="Pesquisar", width=10, command=gui_pesquisar_contato)
btn_pesquisar.grid(row=0, column=1, padx=5)

btn_mostrar_todos = tk.Button(frame_buttons, text="Mostrar Todos", width=12, command=atualizar_treeview)
btn_mostrar_todos.grid(row=0, column=2, padx=5)

frame_tree = tk.Frame(root, pady=10)
frame_tree.pack(fill="both", expand=True, padx=10)

colunas = ("id", "nome", "telefone", "email")
tree = ttk.Treeview(frame_tree, columns=colunas, show="headings")

tree.heading("id", text="ID")
tree.column("id", width=40)
tree.heading("nome", text="Nome")
tree.column("nome", width=150)
tree.heading("telefone", text="Telefone")
tree.column("telefone", width=100)
tree.heading("email", text="Email")
tree.column("email", width=150)

scrollbar = ttk.Scrollbar(frame_tree, orient=tk.VERTICAL, command=tree.yview)
tree.configure(yscroll=scrollbar.set)
scrollbar.pack(side="right", fill="y")
tree.pack(side="left", fill="both", expand=True)

root.mainloop()