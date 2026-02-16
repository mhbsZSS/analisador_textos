import string

def limpar_texto(texto):
    """Remove pontuação e normaliza o texto."""
    tradutor = str.maketrans('', '', string.punctuation)
    return texto.translate(tradutor).lower()

def gerar_grafico_terminal(ranking, total_palavras, limite=10):
    """Gera um gráfico de barras simples usando caracteres do teclado."""
    print("\n📊 GRÁFICO DE FREQUÊNCIA (Top 10)")
    print("-" * 50)
    
    # Pegamos o valor da palavra mais frequente para servir de escala (100%)
    max_frequencia = ranking[0][1]
    largura_maxima_barra = 30 

    for palavra, qtd in ranking[:limite]:
        # Cálculo proporcional para o tamanho da barra
        tamanho_barra = int((qtd / max_frequencia) * largura_maxima_barra)
        barra = "█" * tamanho_barra
        percentual = (qtd / total_palavras) * 100
        
        print(f"{palavra:<15} | {barra} {qtd} ({percentual:.1f}%)")
    print("-" * 50)

def analisar_texto(texto_bruto):
    texto_limpo = limpar_texto(texto_bruto)
    palavras = [p for p in texto_limpo.split() if len(p) > 2] # Filtra conectivos curtos
    
    if not palavras:
        return None

    contagem = {}
    for p in palavras:
        contagem[p] = contagem.get(p, 0) + 1
    
    ranking = sorted(contagem.items(), key=lambda x: x[1], reverse=True)
    
    return {
        "total_palavras": len(palavras),
        "total_caracteres": len(texto_bruto),
        "ranking": ranking
    }

def executar():
    print("--- 📝 ANALISADOR DE TEXTO COM DATA-VIZ ---")
    print("Insira o texto e pressione 'Enter' duas vezes para analisar:")
    
    linhas = []
    while True:
        linha = input()
        if linha == "": break
        linhas.append(linha)
            
    texto_completo = " ".join(linhas)
    
    if not texto_completo.strip():
        print("❌ Texto vazio!")
        return

    res = analisar_texto(texto_completo)

    print(f"\n✅ Análise concluída!")
    print(f"Total de palavras analisadas (ignorando conectivos curtos): {res['total_palavras']}")
    
    gerar_grafico_terminal(res['ranking'], res['total_palavras'])

if __name__ == "__main__":
    executar()