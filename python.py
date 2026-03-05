def get_valid_input(prompt):
    while True:
        try:
            val = int(input(prompt))
            if 1 <= val <= 100:
                return val
            else:
                print("❌ Número fora do intervalo (1-100).")
        except ValueError:
            print("❌ Entrada inválida. Digite apenas números.")

            print("Escolha a dificuldade:")
print("1. Fácil (10 tentativas)")
print("2. Normal (6 tentativas)")
print("3. Difícil (4 tentativas)")
# ... logic to set max_attempts

for attempt in range(1, max_attempts + 1):
    # Get guess
    # Check win
    # Check loss (if loop finishes)
    # Calculate distance for Hot/Cold
    # Update score
    # Add to history  

    diff = abs(secret - guess)
if diff <= 5: hint = "PEGANDO FOGO 🔥"
elif diff <= 10: hint = "Quente 😅"
elif diff <= 20: hint = "Morno 🙂"
else: hint = "Frio 🥶"

import random

# Comentário obrigatório de IA:
# Este código foi gerado com auxílio de inteligência artificial para atender aos requisitos solicitados.

def obter_numero_valido(mensagem):
    """
    Função auxiliar para garantir que o usuário digite um número inteiro
    entre 1 e 100.
    """
    while True:
        try:
            valor = int(input(mensagem))
            if 1 <= valor <= 100:
                return valor
            else:
                print("❌ Erro: O número deve estar entre 1 e 100.")
        except ValueError:
            print("❌ Erro: Por favor, digite apenas números inteiros.")

def calcular_dica_quente_frio(distancia):
    """
    Requisito Bônus: Dica 'quente/frio' baseada na distância.
    """
    if distancia <= 5:
        return "🔥 PEGANDO FOGO 🔥"
    elif distancia <= 10:
        return "😅 Quente"
    elif distancia <= 20:
        return "🙂 Morno"
    else:
        return "🥶 Frio"

def jogar():
    print("=" * 30)
    print("Bem-vindo ao Desafio do 1 ao 100!")
    print("=" * 30)

    # Requisito Bônus: Seleção de dificuldade
    print("\nEscolha a dificuldade:")
    print("1. Fácil (10 tentativas)")
    print("2. Normal (6 tentativas)")
    print("3. Difícil (4 tentativas)")
    
    while True:
        try:
            opcao = int(input("Opção (1-3): "))
            if opcao == 1:
                max_tentativas = 10
                dificuldade = "Fácil"
                break
            elif opcao == 2:
                max_tentativas = 6
                dificuldade = "Normal"
                break
            elif opcao == 3:
                max_tentativas = 4
                dificuldade = "Difícil"
                break
            else:
                print("Opção inválida. Tente novamente.")
        except ValueError:
            print("Opção inválida. Digite 1, 2 ou 3.")

    # Inicialização do jogo
    numero_secreto = random.randint(1, 100)
    tentativas_feitas = 0
    score_inicial = 1000
    pontos_perdidos_por_erro = 100
    historico_palpites = []
    pontos = score_inicial

    print(f"\n🎮 Jogo iniciado na dificuldade: {dificuldade}")
    print(f"Você tem {max_tentativas} tentativas para adivinhar.")

    while tentativas_feitas < max_tentativas:
        tentativas_feitas += 1
        print(f"\n--- Tentativa {tentativas_feitas} de {max_tentativas} ---")
        
        palpite = obter_numero_valido("Digite seu palpite (1-100): ")
        historico_palpites.append(palpite)
        
        diferenca = abs(palpite - numero_secreto)
        
        if palpite == numero_secreto:
            print(f"\n✅ ACERTOU! O número era {numero_secreto}.")
            print(f"🏆 Você venceu com {max_tentativas - tentativas_feitas + 1} tentativas!")
            print(f"💰 Pontuação Final: {pontos}")
            return True # Vitória
        else:
            # Requisito Obrigatório: Dicas de Maior/Menor
            if palpite < numero_secreto:
                print("📈 O número secreto é MAIOR.")
            else:
                print("📉 O número secreto é MENOR.")
            
            # Requisito Bônus: Dica Quente/Frio
            print(f"🌡️ {calcular_dica_quente_frio(diferenca)}")
            
            # Requisito Bônus: Sistema de Pontos
            pontos -= pontos_perdidos_por_erro
            print(f"💸 Pontos atuais: {pontos}")

    # Fim do jogo (Derrota)
    print("\n" + "=" * 30)
    print("💀 FIM DE JOGO")
    print(f"O número secreto era: {numero_secreto}")
    print(f"💰 Pontuação Final: {pontos}")
    return False # Derrota

def mostrar_historico(historico):
    """
    Requisito Bônus: Guardar e mostrar histórico.
    """
    if not historico:
        return
    print("\n📜 Histórico de Palpites:")
    print(" -> ".join(map(str, historico)))

def main():
    while True:
        jogar()
        mostrar_historico(jogar.__globals__.get('historico_palpites', [])) # Nota: O histórico está dentro da função jogar, 
                                                                            # então vamos simplificar para mostrar no final da função jogar.
        
        # Requisito Bônus: Perguntar se quer jogar novamente
        print("\n" + "=" * 30)
        jogar_novamente = input("Deseja jogar novamente? (s/n): ").strip().lower()
        if jogar_novamente != 's':
            print("Obrigado por jogar! Até a próxima.")
            break
        print("\n" + "=" * 30)

if __name__ == "__main__":
    # Ajuste para permitir mostrar o histórico corretamente no loop principal
    # Reescrevendo a estrutura para passar o histórico corretamente
    pass

# Reestruturação para garantir que o histórico seja acessível e o código funcione perfeitamente
def main_corrigido():
    while True:
        print("=" * 30)
        print("Bem-vindo ao Desafio do 1 ao 100!")
        print("=" * 30)

        # Seleção de dificuldade (Bônus)
        print("\nEscolha a dificuldade:")
        print("1. Fácil (10 tentativas)")
        print("2. Normal (6 tentativas)")
        print("3. Difícil (4 tentativas)")
        
        max_tentativas = 6 # Padrão obrigatório
        dificuldade = "Normal"
        
        while True:
            try:
                opcao = int(input("Opção (1-3): "))
                if opcao == 1:
                    max_tentativas = 10
                    dificuldade = "Fácil"
                    break
                elif opcao == 2:
                    max_tentativas = 6
                    dificuldade = "Normal"
                    break
                elif opcao == 3:
                    max_tentativas = 4
                    dificuldade = "Difícil"
                    break
                else:
                    print("Opção inválida.")
            except ValueError:
                print("Opção inválida.")

        numero_secreto = random.randint(1, 100)
        tentativas_feitas = 0
        pontos = 1000
        historico = []

        print(f"\n🎮 Jogo iniciado: {dificuldade} ({max_tentativas} tentativas)")

        while tentativas_feitas < max_tentativas:
            tentativas_feitas += 1
            print(f"\nTentativa {tentativas_feitas} de {max_tentativas}")
            
            palpite = obter_numero_valido("Digite seu palpite (1-100): ")
            historico.append(palpite)
            
            diferenca = abs(palpite - numero_secreto)
            
            if palpite == numero_secreto:
                print(f"\n✅ ACERTOU! O número era {numero_secreto}.")
                print(f"🏆 Vitória! Pontos finais: {pontos}")
                break
            else:
                if palpite < numero_secreto:
                    print("📈 O número secreto é MAIOR.")
                else:
                    print("📉 O número secreto é MENOR.")
                
                # Dica Quente/Frio (Bônus)
                print(f"🌡️ {calcular_dica_quente_frio(diferenca)}")
                
                # Sistema de Pontos (Bônus)
                pontos -= 100
                print(f"💸 Pontos atuais: {pontos}")
        else:
            print("\n💀 FIM DE JOGO")
            print(f"O número secreto era: {numero_secreto}")
            print(f"💰 Pontuação Final: {pontos}")

        # Mostrar Histórico (Bônus)
        if historico:
            print("\n📜 Histórico de Palpites: " + " -> ".join(map(str, historico)))

        # Perguntar se quer jogar novamente (Bônus)
        print("\n" + "=" * 30)
        jogar_novamente = input("Deseja jogar novamente? (s/n): ").strip().lower()
        if jogar_novamente != 's':
            print("Obrigado por jogar! Até a próxima.")
            break
        print("\n" + "=" * 30)

if __name__ == "__main__":
    main_corrigido()