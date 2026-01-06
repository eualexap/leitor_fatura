import pdfplumber # Importanto a ferramenta que vai ler o PDF

# Variável para guardar todo o texto das parcelas (o acumulador)
texto_das_parcelas = ""

# A nossa flag (o botão de REC)
encontrou_inicio = False

# Abrindo o arquivo PDF
# o "with" é um gerenciador de contexto. Ele garante que o arquivo será fechado corretamente depois que terminarmos de usar, mesmo se der erro.

with pdfplumber.open('fatura.pdf') as pdf:
# 'with' garante que o arquivo abre e feche no SO mesmo se houver problemas
# 'as pdf' atribuir o arquivo a a variável 'pdf'

    # 1. O loop 'fo'
    # Tradução: "Para cada 'pagina' dentro da lista 'pdf.pages'..."
    for pagina in pdf.pages:

        # Extraímos o texto da página atual do loop
        texto = pagina.extract_text()

        # A condicional 'if'
        # Verificamos se a frase específica existe dentro da variável 'texto'
        if "Compras parceladas - próximas faturas" in texto:
            encontrou_inicio = True # Ligamos o REC!
            print(f"---Início encontrado na página {pagina.page_number}---")

        # Se o gravador estiver ligado...
        if encontrou_inicio == True:
            texto_das_parcelas += texto + "\n"
            
            # Verifica o Gatilho de Fim (DENTRO do bloco de gravação)
            if "Próxima fatura" in texto:
                print(f"--- Fim encontrado na página {pagina.page_number}. Parando. ---")
                break

print(texto_das_parcelas)

