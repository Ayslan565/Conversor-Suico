import customtkinter as ctk
from tkinter import filedialog, messagebox
import pypandoc
import os
import glob

# Configurações de aparência
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Conversor Multi-Arquivos v3.0")
        self.geometry("700x500")

        # Lista para armazenar múltiplos caminhos
        self.arquivos_selecionados = []
        
        # --- Interface ---
        self.grid_columnconfigure(0, weight=1)

        self.label_titulo = ctk.CTkLabel(self, text="Conversor de Documentos", font=("Arial", 24, "bold"))
        self.label_titulo.pack(pady=20)

        # Frame de Botões de Seleção
        self.frame_btns = ctk.CTkFrame(self)
        self.frame_btns.pack(pady=10, padx=20, fill="x")

        self.btn_arq = ctk.CTkButton(self.frame_btns, text="Selecionar Arquivos (Vários)", 
                                     command=self.selecionar_multiplos)
        self.btn_arq.grid(row=0, column=0, padx=20, pady=15)

        self.btn_pasta = ctk.CTkButton(self.frame_btns, text="Selecionar Pasta Inteira", 
                                       fg_color="gray", command=self.selecionar_pasta)
        self.btn_pasta.grid(row=0, column=1, padx=20, pady=15)

        # Área de texto para listar arquivos selecionados
        self.txt_lista = ctk.CTkTextbox(self, height=150, width=600)
        self.txt_lista.pack(pady=10, padx=20)
        self.txt_lista.insert("0.0", "Nenhum arquivo selecionado...")
        self.txt_lista.configure(state="disabled")

        # Opções de Formato
        self.label_opcoes = ctk.CTkLabel(self, text="Converter para:")
        self.label_opcoes.pack(pady=(10, 0))

        self.combo_ext = ctk.CTkComboBox(self, values=["docx", "pdf", "html", "md", "txt"])
        self.combo_ext.set("docx")
        self.combo_ext.pack(pady=10)

        # Barra de Progresso
        self.progresso = ctk.CTkProgressBar(self)
        self.progresso.pack(pady=10, padx=20, fill="x")
        self.progresso.set(0)

        # Botão de Ação
        self.btn_executar = ctk.CTkButton(self, text="INICIAR CONVERSÃO", height=50, 
                                          font=("Arial", 16, "bold"), fg_color="#1f6aa5", 
                                          command=self.processar)
        self.btn_executar.pack(pady=20)

    def atualizar_lista_visual(self):
        self.txt_lista.configure(state="normal")
        self.txt_lista.delete("1.0", "end")
        if not self.arquivos_selecionados:
            self.txt_lista.insert("1.0", "Nenhum arquivo selecionado...")
        else:
            for f in self.arquivos_selecionados:
                self.txt_lista.insert("end", f"{os.path.basename(f)}\n")
        self.txt_lista.configure(state="disabled")

    def selecionar_multiplos(self):
        arquivos = filedialog.askopenfilenames(title="Selecione um ou mais arquivos", 
                                              filetypes=[("Ebooks/Docs", "*.epub *.docx *.md *.html")])
        if arquivos:
            self.arquivos_selecionados = list(arquivos)
            self.atualizar_lista_visual()

    def selecionar_pasta(self):
        pasta = filedialog.askdirectory(title="Selecione a pasta")
        if pasta:
            # Busca todos os epubs da pasta
            self.arquivos_selecionados = glob.glob(os.path.join(pasta, "*.epub"))
            self.atualizar_lista_visual()

    def processar(self):
        if not self.arquivos_selecionados:
            messagebox.showwarning("Aviso", "Selecione arquivos antes de começar!")
            return

        ext = self.combo_ext.get()
        self.btn_executar.configure(state="disabled", text="Convertendo...")
        
        erros = 0
        total = len(self.arquivos_selecionados)

        for i, arquivo_entrada in enumerate(self.arquivos_selecionados):
            try:
                # Gera nome de saída
                nome_base = os.path.splitext(arquivo_entrada)[0]
                arquivo_saida = f"{nome_base}.{ext}"
                
                # Conversão
                pypandoc.convert_file(arquivo_entrada, ext, outputfile=arquivo_saida)
                
                # Atualiza progresso
                self.progresso.set((i + 1) / total)
                self.update_idletasks()
            except Exception as e:
                print(f"Erro em {arquivo_entrada}: {e}")
                erros += 1

        self.btn_executar.configure(state="normal", text="INICIAR CONVERSÃO")
        
        if erros == 0:
            messagebox.showinfo("Sucesso", f"{total} arquivos convertidos com sucesso!")
        else:
            messagebox.showwarning("Concluído com avisos", f"Conversão terminada.\nSucessos: {total-erros}\nErros: {erros}")

if __name__ == "__main__":
    app = App()
    app.mainloop()