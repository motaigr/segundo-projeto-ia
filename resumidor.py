import g4f

def perguntar_pra_ia(texto_para_resumir):
    print("🤖 A IA está pensando... (isso pode levar alguns segundos)")
    
    try:
        # Criando a conexão com o modelo de linguagem
        response = g4f.ChatCompletion.create(
            model=g4f.models.gpt_4,
            messages=[{"role": "user", "content": f"Resuma o texto abaixo em 3 tópicos curtos e objetivos:\n\n{texto_para_resumir}"}],
        )
        return response
    except Exception as e:
        return f"Erro ao conectar: {e}"

# Exemplo de um texto longo sobre Tecnologia
texto_exemplo = """
A Inteligência Artificial Generativa representa uma mudança de paradigma na computação. 
Diferente da IA tradicional, que apenas classifica dados, a generativa consegue criar 
conteúdos inéditos, como textos, imagens e códigos de programação. Isso é possível 
graças a modelos treinados em volumes massivos de dados, permitindo que a máquina 
aprenda padrões complexos da linguagem humana.
"""

print("\n--- RESUMO DA IA ---")
resultado = perguntar_pra_ia(texto_exemplo)
print(resultado)