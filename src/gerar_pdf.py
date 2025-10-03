# gerar_pdf.py
# ------------------------------------------
# Script para gerar o Ebook "Primeiros Passos na Impressão 3D"
# utilizando a biblioteca ReportLab
# ------------------------------------------

from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak
from reportlab.lib.styles import getSampleStyleSheet

# Caminho de saída do PDF
pdf_path = "../Ebook_Primeiros_Passos_3D.pdf"

# Configurações básicas de estilo
styles = getSampleStyleSheet()

# Função para ajustar imagens sem distorcer
def ajusta_imagem(path, max_width=400):
    img = Image(path)
    iw, ih = img.drawWidth, img.drawHeight
    fator = max_width / iw
    img.drawWidth = iw * fator
    img.drawHeight = ih * fator
    return img

# Conteúdo do ebook
conteudo = [
    {
        "titulo": "",
        "texto": "",
        "imagem": "../imagens/capa.png"
    },
    {
        "titulo": "Página 1 - Introdução",
        "texto": "Bem-vindo ao mundo da Impressão 3D!\n\n"
                 "Este guia rápido foi feito para quem está começando agora. "
                 "Aqui você vai entender os primeiros passos para usar sua impressora 3D, "
                 "desde a preparação até a primeira impressão.",
        "imagem": "../imagens/pagina1.png"
    },
    {
        "titulo": "Página 2 - Preparação",
        "texto": "Antes de começar a imprimir, siga estes passos:\n\n"
                 "1. Monte e calibre sua impressora.\n\n"
                 "2. Instale o fatiador (como Cura) no computador.\n\n"
                 "3. Ajuste as configurações básicas (temperatura, altura da camada, velocidade).",
        "imagem": "../imagens/pagina2.png"
    },
    {
        "titulo": "Página 3 - Primeira Impressão",
        "texto": "Agora é hora de imprimir seu primeiro modelo!\n\n"
                 "1. Baixe ou crie um modelo 3D.\n\n"
                 "2. Exporte no fatiador para o cartão de memória.\n\n"
                 "3. Insira o cartão na impressora e inicie a impressão.\n\n"
                 "💡 Dica: comece com objetos pequenos para testar.",
        "imagem": "../imagens/pagina3.png"
    },
    {
        "titulo": "Página 4 - Agradecimento",
        "texto": "Agradeço a todos que estão lendo esse guia rápido!\n\n"
                 "Espero que este material ajude você a dar os primeiros passos no mundo incrível "
                 "da impressão 3D.",
        "imagem": None
    },
    {
        "titulo": "Página 5",
        "texto": "",
        "imagem": "../imagens/pagina4.png"
    }
]

# Criando o PDF
def gerar_ebook():
    doc = SimpleDocTemplate(pdf_path, pagesize=A4)
    story = []

    for idx, item in enumerate(conteudo):
        if item["titulo"]:
            story.append(Paragraph(f"<b>{item['titulo']}</b>", styles["Title"]))
            story.append(Spacer(1, 12))
        if item["texto"]:
            story.append(Paragraph(item["texto"], styles["Normal"]))
            story.append(Spacer(1, 12))
        if item["imagem"]:
            img = ajusta_imagem(item["imagem"], max_width=400)
            story.append(img)
            story.append(Spacer(1, 24))
        if idx < len(conteudo) - 1:
            story.append(PageBreak())

    doc.build(story)
    print(f"Ebook gerado com sucesso em: {pdf_path}")


if __name__ == "__main__":
    gerar_ebook()
