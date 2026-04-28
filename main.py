
"""
main.py
Sistema de gerenciamento de eventos da A314 Graus com Tkinter.
Visual clean, minimalista e profissional usando apenas bibliotecas nativas.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

from database import (
    inicializar_banco,
    cadastrar_banda,
    listar_bandas,
    atualizar_banda,
    excluir_banda,
    cadastrar_local,
    listar_locais,
    atualizar_local,
    excluir_local,
    cadastrar_evento,
    listar_eventos,
    atualizar_evento,
    excluir_evento,
    listar_bandas_por_evento,
    buscar_eventos_por_data,
    buscar_eventos_por_local,
    exportar_eventos_csv,
)


class SistemaEventos:
    def __init__(self, root):
        self.root = root
        self.root.title("A314 Graus | Gerenciamento de Shows e Festivais")
        self.root.geometry("1240x720")
        self.root.resizable(False, False)
        self.root.configure(bg="#f5f7fb")

        self.banda_id = None
        self.local_id = None
        self.evento_id = None

        self.configurar_estilo()
        self.criar_interface()
        self.atualizar_tudo()

    def configurar_estilo(self):
        self.cores = {
            "bg": "#f5f7fb",
            "card": "#ffffff",
            "linha": "#e5e7eb",
            "texto": "#111827",
            "texto_suave": "#6b7280",
            "primaria": "#0f172a",
            "azul": "#2563eb",
            "verde": "#16a34a",
            "vermelho": "#dc2626",
            "cinza": "#4b5563",
        }

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TNotebook",
            background=self.cores["bg"],
            borderwidth=0
        )

        style.configure(
            "TNotebook.Tab",
            background="#eef2f7",
            foreground=self.cores["texto"],
            padding=(16, 9),
            font=("Segoe UI", 10, "bold"),
            borderwidth=0
        )

        style.map(
            "TNotebook.Tab",
            background=[("selected", "#ffffff")],
            foreground=[("selected", self.cores["azul"])]
        )

        style.configure(
            "Treeview",
            font=("Segoe UI", 10),
            rowheight=30,
            background="#ffffff",
            fieldbackground="#ffffff",
            foreground=self.cores["texto"],
            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",
            font=("Segoe UI", 10, "bold"),
            background="#f3f4f6",
            foreground="#374151",
            relief="flat"
        )

        style.map("Treeview", background=[("selected", "#dbeafe")], foreground=[("selected", "#111827")])

    def criar_interface(self):
        self.criar_header()

        self.container = tk.Frame(self.root, bg=self.cores["bg"])
        self.container.pack(fill="both", expand=True, padx=22, pady=(0, 18))

        self.notebook = ttk.Notebook(self.container)
        self.notebook.pack(fill="both", expand=True)

        self.aba_bandas = tk.Frame(self.notebook, bg=self.cores["bg"])
        self.aba_locais = tk.Frame(self.notebook, bg=self.cores["bg"])
        self.aba_eventos = tk.Frame(self.notebook, bg=self.cores["bg"])
        self.aba_relatorios = tk.Frame(self.notebook, bg=self.cores["bg"])

        self.notebook.add(self.aba_bandas, text="Bandas / Artistas")
        self.notebook.add(self.aba_locais, text="Locais")
        self.notebook.add(self.aba_eventos, text="Shows / Eventos")
        self.notebook.add(self.aba_relatorios, text="Relatórios e Buscas")

        self.criar_aba_bandas()
        self.criar_aba_locais()
        self.criar_aba_eventos()
        self.criar_aba_relatorios()

    def criar_header(self):
        header = tk.Frame(self.root, bg=self.cores["bg"], height=82)
        header.pack(fill="x", padx=22, pady=(16, 8))
        header.pack_propagate(False)

        bloco = tk.Frame(header, bg=self.cores["bg"])
        bloco.pack(side="left", fill="y")

        tk.Label(
            bloco,
            text="A314 Graus",
            bg=self.cores["bg"],
            fg=self.cores["texto"],
            font=("Segoe UI", 22, "bold")
        ).pack(anchor="w")

        tk.Label(
            bloco,
            text="Gerenciamento de shows, festivais, locais e artistas",
            bg=self.cores["bg"],
            fg=self.cores["texto_suave"],
            font=("Segoe UI", 10)
        ).pack(anchor="w")

        badge = tk.Label(
            header,
            text="Sistema interno",
            bg="#e0f2fe",
            fg="#0369a1",
            font=("Segoe UI", 9, "bold"),
            padx=12,
            pady=6
        )
        badge.pack(side="right", pady=18)

    def card(self, master, titulo):
        frame = tk.Frame(master, bg=self.cores["card"], highlightbackground=self.cores["linha"], highlightthickness=1)
        frame.pack(fill="x", padx=2, pady=12)

        titulo_frame = tk.Frame(frame, bg=self.cores["card"])
        titulo_frame.pack(fill="x", padx=16, pady=(12, 4))

        tk.Label(
            titulo_frame,
            text=titulo,
            bg=self.cores["card"],
            fg=self.cores["texto"],
            font=("Segoe UI", 12, "bold")
        ).pack(anchor="w")

        conteudo = tk.Frame(frame, bg=self.cores["card"])
        conteudo.pack(fill="x", padx=16, pady=(4, 16))

        return conteudo

    def card_tabela(self, master, titulo):
        frame = tk.Frame(master, bg=self.cores["card"], highlightbackground=self.cores["linha"], highlightthickness=1)
        frame.pack(fill="both", expand=True, padx=2, pady=(0, 12))

        tk.Label(
            frame,
            text=titulo,
            bg=self.cores["card"],
            fg=self.cores["texto"],
            font=("Segoe UI", 12, "bold")
        ).pack(anchor="w", padx=16, pady=(12, 8))

        conteudo = tk.Frame(frame, bg=self.cores["card"])
        conteudo.pack(fill="both", expand=True, padx=16, pady=(0, 16))

        return conteudo

    def label(self, master, texto, row, col):
        tk.Label(
            master,
            text=texto,
            bg=self.cores["card"],
            fg=self.cores["texto"],
            font=("Segoe UI", 10),
            width=16,
            anchor="w"
        ).grid(row=row, column=col, padx=(0, 8), pady=6, sticky="w")

    def entry(self, master, row, col, width=40):
        entrada = tk.Entry(
            master,
            width=width,
            font=("Segoe UI", 10),
            relief="solid",
            bd=1,
            highlightthickness=1,
            highlightcolor="#93c5fd",
            highlightbackground="#d1d5db"
        )
        entrada.grid(row=row, column=col, padx=(0, 18), pady=6, sticky="w")
        return entrada

    def botao(self, master, texto, comando, cor=None, largura=14):
        if cor is None:
            cor = self.cores["primaria"]

        return tk.Button(
            master,
            text=texto,
            command=comando,
            bg=cor,
            fg="white",
            activebackground=cor,
            activeforeground="white",
            relief="flat",
            bd=0,
            width=largura,
            height=1,
            font=("Segoe UI", 9, "bold"),
            cursor="hand2",
            padx=6,
            pady=5
        )

    def botoes_padrao(self, master, salvar, editar, excluir, limpar):
        botoes = tk.Frame(master, bg=self.cores["card"])
        botoes.grid(row=5, column=0, columnspan=4, pady=(12, 0), sticky="w")

        self.botao(botoes, "Cadastrar", salvar, self.cores["primaria"]).pack(side="left", padx=(0, 8))
        self.botao(botoes, "Atualizar", editar, self.cores["azul"]).pack(side="left", padx=(0, 8))
        self.botao(botoes, "Excluir", excluir, self.cores["vermelho"]).pack(side="left", padx=(0, 8))
        self.botao(botoes, "Limpar", limpar, self.cores["cinza"]).pack(side="left", padx=(0, 8))

    # BANDAS
    def criar_aba_bandas(self):
        form = self.card(self.aba_bandas, "Cadastro de Bandas / Artistas")

        self.label(form, "Nome", 0, 0)
        self.entry_banda_nome = self.entry(form, 0, 1, 46)

        self.label(form, "Gênero musical", 1, 0)
        self.entry_banda_genero = self.entry(form, 1, 1, 46)

        self.label(form, "Contato", 2, 0)
        self.entry_banda_contato = self.entry(form, 2, 1, 46)

        self.botoes_padrao(form, self.salvar_banda, self.editar_banda, self.remover_banda, self.limpar_banda)

        tabela_frame = self.card_tabela(self.aba_bandas, "Bandas / Artistas cadastrados")

        cols = ("id", "nome", "genero", "contato")
        self.tree_bandas = ttk.Treeview(tabela_frame, columns=cols, show="headings")
        for col, texto, largura in [
            ("id", "ID", 70),
            ("nome", "Nome", 340),
            ("genero", "Gênero", 240),
            ("contato", "Contato", 280),
        ]:
            self.tree_bandas.heading(col, text=texto)
            self.tree_bandas.column(col, width=largura, anchor="center")

        self.tree_bandas.pack(fill="both", expand=True)
        self.tree_bandas.bind("<<TreeviewSelect>>", self.selecionar_banda)

    def salvar_banda(self):
        nome = self.entry_banda_nome.get().strip()
        genero = self.entry_banda_genero.get().strip()
        contato = self.entry_banda_contato.get().strip()

        if not nome or not genero or not contato:
            messagebox.showwarning("Atenção", "Preencha todos os campos da banda.")
            return

        cadastrar_banda(nome, genero, contato)
        messagebox.showinfo("Sucesso", "Banda cadastrada com sucesso.")
        self.limpar_banda()
        self.atualizar_tudo()

    def editar_banda(self):
        if not self.banda_id:
            messagebox.showwarning("Atenção", "Selecione uma banda.")
            return

        nome = self.entry_banda_nome.get().strip()
        genero = self.entry_banda_genero.get().strip()
        contato = self.entry_banda_contato.get().strip()

        if not nome or not genero or not contato:
            messagebox.showwarning("Atenção", "Preencha todos os campos.")
            return

        atualizar_banda(self.banda_id, nome, genero, contato)
        messagebox.showinfo("Sucesso", "Banda atualizada com sucesso.")
        self.limpar_banda()
        self.atualizar_tudo()

    def remover_banda(self):
        if not self.banda_id:
            messagebox.showwarning("Atenção", "Selecione uma banda.")
            return

        if messagebox.askyesno("Confirmar", "Deseja excluir esta banda?"):
            excluir_banda(self.banda_id)
            messagebox.showinfo("Sucesso", "Banda excluída com sucesso.")
            self.limpar_banda()
            self.atualizar_tudo()

    def selecionar_banda(self, event):
        item = self.tree_bandas.selection()
        if not item:
            return

        valores = self.tree_bandas.item(item[0], "values")
        self.banda_id = valores[0]

        self.entry_banda_nome.delete(0, tk.END)
        self.entry_banda_nome.insert(0, valores[1])

        self.entry_banda_genero.delete(0, tk.END)
        self.entry_banda_genero.insert(0, valores[2])

        self.entry_banda_contato.delete(0, tk.END)
        self.entry_banda_contato.insert(0, valores[3])

    def limpar_banda(self):
        self.banda_id = None
        self.entry_banda_nome.delete(0, tk.END)
        self.entry_banda_genero.delete(0, tk.END)
        self.entry_banda_contato.delete(0, tk.END)

    def atualizar_bandas(self):
        self.tree_bandas.delete(*self.tree_bandas.get_children())
        for banda in listar_bandas():
            self.tree_bandas.insert("", tk.END, values=banda)

    # LOCAIS
    def criar_aba_locais(self):
        form = self.card(self.aba_locais, "Cadastro de Locais")

        self.label(form, "Nome", 0, 0)
        self.entry_local_nome = self.entry(form, 0, 1, 50)

        self.label(form, "Endereço", 1, 0)
        self.entry_local_endereco = self.entry(form, 1, 1, 50)

        self.label(form, "Capacidade", 2, 0)
        self.entry_local_capacidade = self.entry(form, 2, 1, 50)

        self.botoes_padrao(form, self.salvar_local, self.editar_local, self.remover_local, self.limpar_local)

        tabela_frame = self.card_tabela(self.aba_locais, "Locais cadastrados")

        cols = ("id", "nome", "endereco", "capacidade")
        self.tree_locais = ttk.Treeview(tabela_frame, columns=cols, show="headings")
        for col, texto, largura in [
            ("id", "ID", 70),
            ("nome", "Nome", 300),
            ("endereco", "Endereço", 440),
            ("capacidade", "Capacidade", 140),
        ]:
            self.tree_locais.heading(col, text=texto)
            self.tree_locais.column(col, width=largura, anchor="center")

        self.tree_locais.pack(fill="both", expand=True)
        self.tree_locais.bind("<<TreeviewSelect>>", self.selecionar_local)

    def salvar_local(self):
        nome = self.entry_local_nome.get().strip()
        endereco = self.entry_local_endereco.get().strip()
        capacidade = self.entry_local_capacidade.get().strip()

        if not nome or not endereco or not capacidade:
            messagebox.showwarning("Atenção", "Preencha todos os campos do local.")
            return

        try:
            capacidade = int(capacidade)
            if capacidade <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Erro", "Capacidade deve ser um número inteiro positivo.")
            return

        cadastrar_local(nome, endereco, capacidade)
        messagebox.showinfo("Sucesso", "Local cadastrado com sucesso.")
        self.limpar_local()
        self.atualizar_tudo()

    def editar_local(self):
        if not self.local_id:
            messagebox.showwarning("Atenção", "Selecione um local.")
            return

        try:
            capacidade = int(self.entry_local_capacidade.get().strip())
            if capacidade <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Erro", "Capacidade deve ser um número inteiro positivo.")
            return

        atualizar_local(
            self.local_id,
            self.entry_local_nome.get().strip(),
            self.entry_local_endereco.get().strip(),
            capacidade
        )

        messagebox.showinfo("Sucesso", "Local atualizado com sucesso.")
        self.limpar_local()
        self.atualizar_tudo()

    def remover_local(self):
        if not self.local_id:
            messagebox.showwarning("Atenção", "Selecione um local.")
            return

        if messagebox.askyesno("Confirmar", "Excluir este local também remove eventos vinculados. Deseja continuar?"):
            excluir_local(self.local_id)
            messagebox.showinfo("Sucesso", "Local excluído com sucesso.")
            self.limpar_local()
            self.atualizar_tudo()

    def selecionar_local(self, event):
        item = self.tree_locais.selection()
        if not item:
            return

        valores = self.tree_locais.item(item[0], "values")
        self.local_id = valores[0]

        self.entry_local_nome.delete(0, tk.END)
        self.entry_local_nome.insert(0, valores[1])

        self.entry_local_endereco.delete(0, tk.END)
        self.entry_local_endereco.insert(0, valores[2])

        self.entry_local_capacidade.delete(0, tk.END)
        self.entry_local_capacidade.insert(0, valores[3])

    def limpar_local(self):
        self.local_id = None
        self.entry_local_nome.delete(0, tk.END)
        self.entry_local_endereco.delete(0, tk.END)
        self.entry_local_capacidade.delete(0, tk.END)

    def atualizar_locais(self):
        self.tree_locais.delete(*self.tree_locais.get_children())
        for local in listar_locais():
            self.tree_locais.insert("", tk.END, values=local)

    # EVENTOS
    def criar_aba_eventos(self):
        form = self.card(self.aba_eventos, "Cadastro de Shows / Eventos")

        self.label(form, "Data", 0, 0)
        self.entry_evento_data = self.entry(form, 0, 1, 32)

        self.label(form, "Local", 1, 0)
        self.combo_locais = ttk.Combobox(form, width=45, state="readonly", font=("Segoe UI", 10))
        self.combo_locais.grid(row=1, column=1, padx=(0, 18), pady=6, sticky="w")

        self.label(form, "Valor ingresso", 2, 0)
        self.entry_evento_valor = self.entry(form, 2, 1, 32)

        tk.Label(
            form,
            text="Bandas",
            bg=self.cores["card"],
            fg=self.cores["texto"],
            font=("Segoe UI", 10),
            width=16,
            anchor="w"
        ).grid(row=0, column=2, padx=(20, 8), pady=6, sticky="nw")

        self.listbox_bandas = tk.Listbox(
            form,
            selectmode="multiple",
            height=6,
            width=44,
            font=("Segoe UI", 10),
            bd=1,
            relief="solid",
            highlightthickness=1,
            highlightbackground="#d1d5db"
        )
        self.listbox_bandas.grid(row=0, column=3, rowspan=3, padx=(0, 10), pady=6, sticky="w")

        botoes = tk.Frame(form, bg=self.cores["card"])
        botoes.grid(row=5, column=0, columnspan=4, pady=(12, 0), sticky="w")

        self.botao(botoes, "Cadastrar", self.salvar_evento, self.cores["primaria"]).pack(side="left", padx=(0, 8))
        self.botao(botoes, "Atualizar", self.editar_evento, self.cores["azul"]).pack(side="left", padx=(0, 8))
        self.botao(botoes, "Excluir", self.remover_evento, self.cores["vermelho"]).pack(side="left", padx=(0, 8))
        self.botao(botoes, "Limpar", self.limpar_evento, self.cores["cinza"]).pack(side="left", padx=(0, 8))
        self.botao(botoes, "Ver Bandas", self.ver_bandas_evento, self.cores["verde"]).pack(side="left", padx=(0, 8))

        tabela_frame = self.card_tabela(self.aba_eventos, "Shows / Eventos cadastrados")

        cols = ("id", "data", "local", "endereco", "capacidade", "valor")
        self.tree_eventos = ttk.Treeview(tabela_frame, columns=cols, show="headings")
        for col, texto, largura in [
            ("id", "ID", 60),
            ("data", "Data", 110),
            ("local", "Local", 240),
            ("endereco", "Endereço", 380),
            ("capacidade", "Capacidade", 110),
            ("valor", "Valor", 110),
        ]:
            self.tree_eventos.heading(col, text=texto)
            self.tree_eventos.column(col, width=largura, anchor="center")

        self.tree_eventos.pack(fill="both", expand=True)
        self.tree_eventos.bind("<<TreeviewSelect>>", self.selecionar_evento)

    def salvar_evento(self):
        data = self.entry_evento_data.get().strip()
        valor = self.entry_evento_valor.get().strip()

        try:
            datetime.strptime(data, "%d/%m/%Y")
            valor = float(valor.replace(",", "."))
            if valor < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Erro", "Confira a data no formato DD/MM/AAAA e o valor do ingresso.")
            return

        local_id = self.pegar_id_combo(self.combo_locais.get())
        bandas_ids = self.pegar_ids_bandas_selecionadas()

        if not local_id:
            messagebox.showwarning("Atenção", "Selecione um local.")
            return

        if not bandas_ids:
            messagebox.showwarning("Atenção", "Selecione pelo menos uma banda.")
            return

        cadastrar_evento(data, local_id, valor, bandas_ids)
        messagebox.showinfo("Sucesso", "Evento cadastrado com sucesso.")
        self.limpar_evento()
        self.atualizar_tudo()

    def editar_evento(self):
        if not self.evento_id:
            messagebox.showwarning("Atenção", "Selecione um evento.")
            return

        try:
            data = self.entry_evento_data.get().strip()
            datetime.strptime(data, "%d/%m/%Y")
            valor = float(self.entry_evento_valor.get().strip().replace(",", "."))
        except ValueError:
            messagebox.showerror("Erro", "Confira a data e o valor.")
            return

        local_id = self.pegar_id_combo(self.combo_locais.get())
        bandas_ids = self.pegar_ids_bandas_selecionadas()

        if not local_id or not bandas_ids:
            messagebox.showwarning("Atenção", "Selecione local e bandas.")
            return

        atualizar_evento(self.evento_id, data, local_id, valor, bandas_ids)
        messagebox.showinfo("Sucesso", "Evento atualizado com sucesso.")
        self.limpar_evento()
        self.atualizar_tudo()

    def remover_evento(self):
        if not self.evento_id:
            messagebox.showwarning("Atenção", "Selecione um evento.")
            return

        if messagebox.askyesno("Confirmar", "Deseja excluir este evento?"):
            excluir_evento(self.evento_id)
            messagebox.showinfo("Sucesso", "Evento excluído com sucesso.")
            self.limpar_evento()
            self.atualizar_tudo()

    def selecionar_evento(self, event):
        item = self.tree_eventos.selection()
        if not item:
            return

        valores = self.tree_eventos.item(item[0], "values")
        self.evento_id = valores[0]

        self.entry_evento_data.delete(0, tk.END)
        self.entry_evento_data.insert(0, valores[1])

        self.entry_evento_valor.delete(0, tk.END)
        self.entry_evento_valor.insert(0, str(valores[5]).replace("R$ ", ""))

        for valor in self.combo_locais["values"]:
            if f" - {valores[2]}" in valor:
                self.combo_locais.set(valor)
                break

        self.listbox_bandas.selection_clear(0, tk.END)
        bandas_evento = listar_bandas_por_evento(self.evento_id)
        ids_evento = [str(b[0]) for b in bandas_evento]

        for index in range(self.listbox_bandas.size()):
            texto = self.listbox_bandas.get(index)
            banda_id = texto.split(" - ")[0]
            if banda_id in ids_evento:
                self.listbox_bandas.selection_set(index)

    def limpar_evento(self):
        self.evento_id = None
        self.entry_evento_data.delete(0, tk.END)
        self.entry_evento_valor.delete(0, tk.END)
        self.combo_locais.set("")
        self.listbox_bandas.selection_clear(0, tk.END)

    def atualizar_eventos(self):
        self.tree_eventos.delete(*self.tree_eventos.get_children())
        for evento in listar_eventos():
            evento = list(evento)
            evento[5] = f"R$ {float(evento[5]):.2f}"
            self.tree_eventos.insert("", tk.END, values=evento)

    def atualizar_combos(self):
        self.combo_locais["values"] = [f"{local[0]} - {local[1]}" for local in listar_locais()]

        self.listbox_bandas.delete(0, tk.END)
        for banda in listar_bandas():
            self.listbox_bandas.insert(tk.END, f"{banda[0]} - {banda[1]}")

    def pegar_id_combo(self, texto):
        if not texto or " - " not in texto:
            return None
        return int(texto.split(" - ")[0])

    def pegar_ids_bandas_selecionadas(self):
        ids = []
        for index in self.listbox_bandas.curselection():
            texto = self.listbox_bandas.get(index)
            ids.append(int(texto.split(" - ")[0]))
        return ids

    def ver_bandas_evento(self):
        if not self.evento_id:
            messagebox.showwarning("Atenção", "Selecione um evento.")
            return

        bandas = listar_bandas_por_evento(self.evento_id)
        if not bandas:
            messagebox.showinfo("Bandas do Evento", "Nenhuma banda vinculada.")
            return

        texto = "\n".join([f"{b[1]} | {b[2]} | {b[3]}" for b in bandas])
        messagebox.showinfo("Bandas do Evento", texto)

    # RELATÓRIOS
    def criar_aba_relatorios(self):
        form = self.card(self.aba_relatorios, "Relatórios e buscas")

        self.botao(form, "Relatório por Data", self.relatorio_shows, self.cores["primaria"], 18).grid(row=0, column=0, padx=(0, 8), pady=6)
        self.botao(form, "Exportar CSV", self.exportar_csv, self.cores["verde"], 16).grid(row=0, column=1, padx=(0, 8), pady=6)

        tk.Label(form, text="Buscar por Data", bg=self.cores["card"], fg=self.cores["texto"], font=("Segoe UI", 10)).grid(row=1, column=0, padx=(0, 8), pady=6, sticky="w")
        self.entry_busca_data = self.entry(form, 1, 1, 30)
        self.botao(form, "Buscar", self.buscar_data, self.cores["azul"], 12).grid(row=1, column=2, padx=(0, 8), pady=6)

        tk.Label(form, text="Buscar por Local", bg=self.cores["card"], fg=self.cores["texto"], font=("Segoe UI", 10)).grid(row=2, column=0, padx=(0, 8), pady=6, sticky="w")
        self.entry_busca_local = self.entry(form, 2, 1, 30)
        self.botao(form, "Buscar", self.buscar_local, self.cores["azul"], 12).grid(row=2, column=2, padx=(0, 8), pady=6)

        tabela_frame = self.card_tabela(self.aba_relatorios, "Resultado")

        cols = ("id", "data", "local", "endereco", "capacidade", "valor")
        self.tree_relatorios = ttk.Treeview(tabela_frame, columns=cols, show="headings")
        for col, texto, largura in [
            ("id", "ID", 60),
            ("data", "Data", 110),
            ("local", "Local", 240),
            ("endereco", "Endereço", 380),
            ("capacidade", "Capacidade", 110),
            ("valor", "Valor", 110),
        ]:
            self.tree_relatorios.heading(col, text=texto)
            self.tree_relatorios.column(col, width=largura, anchor="center")

        self.tree_relatorios.pack(fill="both", expand=True)

    def preencher_relatorio(self, dados):
        self.tree_relatorios.delete(*self.tree_relatorios.get_children())
        for linha in dados:
            linha = list(linha)
            linha[5] = f"R$ {float(linha[5]):.2f}"
            self.tree_relatorios.insert("", tk.END, values=linha)

    def relatorio_shows(self):
        self.preencher_relatorio(listar_eventos())

    def buscar_data(self):
        self.preencher_relatorio(buscar_eventos_por_data(self.entry_busca_data.get().strip()))

    def buscar_local(self):
        self.preencher_relatorio(buscar_eventos_por_local(self.entry_busca_local.get().strip()))

    def exportar_csv(self):
        arquivo = exportar_eventos_csv()
        messagebox.showinfo("Sucesso", f"Arquivo exportado com sucesso: {arquivo}")

    def atualizar_tudo(self):
        self.atualizar_bandas()
        self.atualizar_locais()
        self.atualizar_combos()
        self.atualizar_eventos()
        self.relatorio_shows()


if __name__ == "__main__":
    inicializar_banco()
    root = tk.Tk()
    app = SistemaEventos(root)
    root.mainloop()
