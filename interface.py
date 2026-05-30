"""
interface.py — Responsável exclusivamente pela interface gráfica com Tkinter.
Um módulo = uma responsabilidade clara.
"""

import tkinter as tk
from tkinter import messagebox
import usuarios


# ──────────────────────────────────────────────
#  Janela de Login
# ──────────────────────────────────────────────

class TelaLogin:
    """Tela de login e cadastro do sistema acadêmico."""

    def __init__(self, root, ao_autenticar):
        """Inicializa a janela de login.

        Parâmetros:
            root         : instância Tk principal.
            ao_autenticar: função chamada após login bem-sucedido,
                           recebe o nome do usuário como argumento.
        """
        self.root = root
        self.ao_autenticar = ao_autenticar

        self.root.title("Login — Sistema Acadêmico")
        self.root.geometry("360x240")
        self.root.resizable(False, False)

        self._construir_interface()

    # ------------------------------------------------------------------
    #  Construção da interface
    # ------------------------------------------------------------------

    def _construir_interface(self):
        """Monta os três frames: título, formulário e botões."""

        # ── Frame de título ──
        frame_titulo = tk.Frame(self.root, pady=10)
        frame_titulo.grid(row=0, column=0, sticky="ew")
        self.root.columnconfigure(0, weight=1)

        tk.Label(
            frame_titulo,
            text="Sistema Acadêmico",
            font=("Arial", 14, "bold"),
        ).pack()

        tk.Label(
            frame_titulo,
            text="Faça login para continuar",
            font=("Arial", 9),
            fg="gray",
        ).pack()

        # ── Frame de formulário ──
        frame_form = tk.Frame(self.root, padx=30, pady=10)
        frame_form.grid(row=1, column=0)

        tk.Label(frame_form, text="Usuário:", anchor="w").grid(
            row=0, column=0, sticky="w", pady=4
        )
        self.entrada_usuario = tk.Entry(frame_form, width=28)
        self.entrada_usuario.grid(row=0, column=1, pady=4, padx=(8, 0))

        tk.Label(frame_form, text="Senha:", anchor="w").grid(
            row=1, column=0, sticky="w", pady=4
        )
        self.entrada_senha = tk.Entry(frame_form, width=28, show="*")
        self.entrada_senha.grid(row=1, column=1, pady=4, padx=(8, 0))

        # Permite pressionar Enter para logar
        self.root.bind("<Return>", lambda _: self._fazer_login())

        # ── Frame de botões ──
        frame_botoes = tk.Frame(self.root, pady=10)
        frame_botoes.grid(row=2, column=0)

        tk.Button(
            frame_botoes,
            text="Login",
            width=12,
            command=self._fazer_login,
        ).grid(row=0, column=0, padx=8)

        tk.Button(
            frame_botoes,
            text="Cadastrar",
            width=12,
            command=self._cadastrar_usuario,
        ).grid(row=0, column=1, padx=8)

    # ------------------------------------------------------------------
    #  Ações dos botões
    # ------------------------------------------------------------------

    def _fazer_login(self):
        """Valida os campos e autentica o usuário."""
        nome  = self.entrada_usuario.get().strip()
        senha = self.entrada_senha.get().strip()

        # Validação: campos vazios
        if not nome or not senha:
            messagebox.showwarning("Campos vazios", "Preencha usuário e senha.")
            return

        if usuarios.verificar_usuario(nome, senha):
            self.root.destroy()          # fecha a tela de login
            self.ao_autenticar(nome)     # chama o sistema principal
        else:
            messagebox.showerror("Acesso negado", "Usuário ou senha incorretos.")
            self.entrada_senha.delete(0, tk.END)

    def _cadastrar_usuario(self):
        """Valida os campos e cadastra um novo usuário."""
        nome  = self.entrada_usuario.get().strip()
        senha = self.entrada_senha.get().strip()

        # Validação: campos vazios
        if not nome or not senha:
            messagebox.showwarning("Campos vazios", "Preencha usuário e senha.")
            return

        # Validação: senha mínima
        if len(senha) < 4:
            messagebox.showwarning(
                "Senha fraca", "A senha deve ter pelo menos 4 caracteres."
            )
            return

        sucesso = usuarios.cadastrar_usuario(nome, senha)
        if sucesso:
            messagebox.showinfo(
                "Cadastro realizado",
                f"Usuário '{nome}' cadastrado com sucesso!\nAgora faça o login."
            )
            self.entrada_senha.delete(0, tk.END)
        else:
            messagebox.showerror(
                "Usuário existente",
                f"O usuário '{nome}' já está cadastrado."
            )


# ──────────────────────────────────────────────
#  Ponto de entrada da interface
# ──────────────────────────────────────────────

def iniciar(ao_autenticar):
    """Cria e exibe a janela de login.

    Parâmetros:
        ao_autenticar: função a ser chamada com o nome do usuário
                       após autenticação bem-sucedida.
    """
    root = tk.Tk()
    TelaLogin(root, ao_autenticar)
    root.mainloop()


if __name__ == "__main__":
    # Teste isolado: exibe a tela de login e imprime o usuário autenticado
    def on_login(nome):
        print(f"Login realizado: {nome}")

    iniciar(on_login)