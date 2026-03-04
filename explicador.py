import g4f

def explicar_didatico(tema_complexo):
    print("🤖 A IA está simplificando o conceito...")
    
    try:
        response = g4f.ChatCompletion.create(
            model=g4f.models.gpt_4,
            messages=[
                # Aqui definimos o "comportamento" da IA
                {"role": "system", "content": "Você é um professor de pré-escola muito paciente e engraçado."},
                {"role": "user", "content": f"Explique o que é {tema_complexo} como se eu tivesse 5 anos de idade. Use uma metáfora com brinquedos ou comida."}
            ],
        )
        return response
    except Exception as e:
        return f"Erro: {e}"

# Teste com algo bem difícil da faculdade
tema = "Computação em Nuvem (Cloud Computing)"

print(f"\n--- EXPLICANDO: {tema} ---")
print(explicar_didatico(tema))