import cv2
import os
from tkinter import Tk, filedialog, messagebox, ttk, Toplevel, Label, StringVar, Button
from PIL import Image
import numpy as np
import tkinter as tk

# ==================== Funções ====================

def selecionar_pasta(mensagem):
    Tk().withdraw()
    pasta = filedialog.askdirectory(title=mensagem)
    if not pasta:
        messagebox.showinfo("Cancelado", "Operação cancelada pelo usuário.")
        return None
    return pasta


def processar_imagem(img, clip=4.5, grid=(6,6), block=25, C=10, afinamento=0):

    # Remover granulado sem alterar letras
    # h=3 leve e não suaviza bordas
    img_denoised = cv2.fastNlMeansDenoising(img, None, h=3, templateWindowSize=7, searchWindowSize=21)

    # CLAHE (contraste sem distorcer letras)
    clahe = cv2.createCLAHE(clipLimit=clip, tileGridSize=grid)
    img_clahe = clahe.apply(img_denoised)

    # Binarização adaptativa
    binarizada = cv2.adaptiveThreshold(
        img_clahe, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY, block, C
    )
    return binarizada



def salvar_tif_1bit_group4(img_array, caminho_saida):
    """
    Converte numpy array para imagem PIL 1-bit e salva com:
    - Group 4
    - 200 DPI
    - extensão .TIF
    """
    Image.fromarray(img_array).convert("1").save(
        caminho_saida,
        compression="group4",
        dpi=(200, 200)
    )


def converter_pasta(entrada, saida):
    """
    Processa todas as imagens mantendo o tamanho original
    e salva em Group4, 1-bit, 200 DPI, .TIF
    """
    os.makedirs(saida, exist_ok=True)
    imagens = [f for f in sorted(os.listdir(entrada)) if f.lower().endswith((".jpg", ".jpeg", ".png", ".tif", ".tiff"))]

    if not imagens:
        messagebox.showwarning("Nenhuma imagem", "Não foram encontradas imagens na pasta selecionada.")
        return

    progresso_win = Toplevel()
    progresso_win.title("Convertendo imagens")
    progresso_win.geometry("450x150")
    progresso_win.resizable(False, False)
    Label(progresso_win, text="Convertendo imagens...").pack(pady=10)
    arquivo_atual_var = StringVar(value="Iniciando...")
    Label(progresso_win, textvariable=arquivo_atual_var).pack()
    barra = ttk.Progressbar(progresso_win, length=400, mode="determinate", maximum=100)
    barra.pack(pady=20)
    percentual_var = StringVar(value="0%")
    Label(progresso_win, textvariable=percentual_var).pack()
    progresso_win.update()

    total = len(imagens)

    for i, arquivo in enumerate(imagens):
        arquivo_atual_var.set(f"Processando imagem {i+1}/{total}")
        progresso_win.update()

        caminho = os.path.join(entrada, arquivo)
        img = cv2.imread(caminho, cv2.IMREAD_GRAYSCALE)
        if img is None:
            continue

        # PROCESSA A IMAGEM INTEIRA (SEM CORTAR)
        img_proc = processar_imagem(img)

        # Nome de saída igual ao original (só troca a extensão)
        nome_base = os.path.splitext(arquivo)[0] + ".TIF"
        caminho_saida = os.path.join(saida, nome_base)

        salvar_tif_1bit_group4(img_proc, caminho_saida)

        percent = int(((i + 1) / total) * 100)
        barra['value'] = percent
        percentual_var.set(f"{percent}%")
        progresso_win.update()

    messagebox.showinfo("Concluído", f"✅ Conversão concluída!\nArquivos salvos em:\n{saida}")
    progresso_win.destroy()


def abrir_conversor():
    entrada = selecionar_pasta("Selecione a pasta com as imagens")
    if not entrada:
        return
    saida = selecionar_pasta("Selecione a pasta de saída para as imagens TIFF")
    if not saida:
        return
    converter_pasta(entrada, saida)


def abrir_funcao_futura():
    """
    Seleciona múltiplas imagens TIFF de uma vez e gera um único multipage.TIF
    """
    messagebox.showinfo(
        "Selecionar imagens",
        "Selecione todas as imagens TIFF desejadas (use CTRL ou SHIFT para múltiplas)."
    )

    arquivos = filedialog.askopenfilenames(
        title="Selecione imagens TIFF",
        filetypes=[("Arquivos TIFF", "*.tif;*.tiff")]
    )

    if not arquivos:
        messagebox.showwarning("Nenhuma imagem", "Nenhuma imagem foi selecionada.")
        return

    messagebox.showinfo(
        "Salvar",
        f"{len(arquivos)} imagem(ns) foram selecionadas.\nEscolha onde salvar o multipage final."
    )

    try:
        pil_imgs = [Image.open(img).convert("1") for img in arquivos]

        saida = filedialog.asksaveasfilename(
            defaultextension=".tif",
            filetypes=[("Arquivo TIFF", "*.TIF")],
            title="Salvar arquivo multipágina"
        )
        if not saida:
            return

        pil_imgs[0].save(
            saida,
            save_all=True,
            append_images=pil_imgs[1:],
            compression="group4",
            dpi=(200, 200),
            format="TIFF"
        )

        messagebox.showinfo("Concluído", f"Arquivo multipágina criado com sucesso!\nSalvo em:\n{saida}")

    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro:\n{e}")


def sair_aplicacao(root):
    resposta = messagebox.askyesno("Sair", "Deseja realmente encerrar o programa?")
    if resposta:
        root.destroy()
        os._exit(0)


# ==================== Interface ====================

def tela_principal():
    root = tk.Tk()
    root.title("🖼️ Conversor de Imagens - Sistema de Digitalização")
    root.geometry("480x400")
    root.resizable(False, False)

    # Centralizar
    root.update_idletasks()
    largura_tela = root.winfo_screenwidth()
    altura_tela = root.winfo_screenheight()
    largura_janela = 480
    altura_janela = 400
    pos_x = (largura_tela // 2) - (largura_janela // 2)
    pos_y = (altura_tela // 2) - (altura_janela // 2)
    root.geometry(f"{largura_janela}x{altura_janela}+{pos_x}+{pos_y}")

    # Fundo
    canvas = tk.Canvas(root, width=480, height=400, highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    for i in range(400):
        cor = f"#{(248 - i//4):02x}{(249 - i//5):02x}{(250 - i//6):02x}"
        canvas.create_line(0, i, 480, i, fill=cor)

    frame = tk.Frame(root, bg="white")
    frame.place(relx=0.5, rely=0.5, anchor="center", width=400, height=330)

    style = ttk.Style()
    style.theme_use("clam")

    style.configure("Bootstrap.TButton",
                    font=("Segoe UI Semibold", 11), padding=10,
                    background="#0d6efd", foreground="white")
    style.map("Bootstrap.TButton", background=[("active", "#0b5ed7")])

    style.configure("Success.TButton",
                    font=("Segoe UI Semibold", 11), padding=10,
                    background="#198754", foreground="white")
    style.map("Success.TButton", background=[("active", "#157347")])

    style.configure("Danger.TButton",
                    font=("Segoe UI Semibold", 11), padding=10,
                    background="#dc3545", foreground="white")
    style.map("Danger.TButton", background=[("active", "#bb2d3b")])

    tk.Label(frame,
             text="📁 Sistema de Conversão de Imagens",
             font=("Segoe UI Black", 16),
             bg="white", fg="#0d6efd").pack(pady=(25, 15))

    ttk.Button(frame, text="Converter Imagens (TIFF)",
               style="Bootstrap.TButton",
               command=abrir_conversor).pack(pady=10, fill="x", padx=50)

    ttk.Button(frame, text="Juntar Imagens (TIFF)",
               style="Success.TButton",
               command=abrir_funcao_futura).pack(pady=10, fill="x", padx=50)

    ttk.Button(frame, text="Sair",
               style="Danger.TButton",
               command=lambda: sair_aplicacao(root)).pack(pady=20, fill="x", padx=50)

    tk.Label(frame, text="Desenvolvido por Gustavo Rocha",
             font=("Segoe UI", 9, "italic"),
             bg="white", fg="#6c757d").pack(side="bottom", pady=5)

    root.mainloop()


# ==================== Execução ====================

if __name__ == "__main__":
    tela_principal()
