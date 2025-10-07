import sys
import re

# ==============================================================================
# CLASSES PRINCIPAIS
# ==============================================================================

class Paciente:
    """
    Representa um paciente na fila, atuando como um nó em uma Lista Duplamente Encadeada.
    """
    def __init__(self, nome, idade, prioridade):
        self.nome = nome
        self.idade = idade
        # Prioridade deve ser 'P' (Prioritário) ou 'N' (Normal)
        self.prioridade = prioridade
        self.proximo = None
        self.anterior = None

class FilaAtendimento:
    """
    Gerencia a fila de pacientes usando Lista Duplamente Encadeada,
    aplicando regras de prioridade e a alternância (7:1).
    """
    def __init__(self, nome='Fila'):
        self.nome = nome
        self.inicio = None
        self.fim = None
        self.total_pacientes_normal = 0
        self.total_pacientes_prioritario = 0
        # Flag para controlar a regra de alternância 7:1
        self.last_served_is_prioritario = False

    # Permite iteração para cálculo de memória
    def __iter__(self):
        temp = self.inicio
        while temp:
            yield temp
            temp = temp.proximo

    def _converte_prioridade(self, prioridade):
        """Padroniza a prioridade para 'P' ou 'N'."""
        return 'P' if prioridade.upper() == 'P' else 'N'

    def adicionar_paciente(self, nome, idade, prioridade):
        """
        Adiciona um paciente na fila, posicionando-o de acordo com a prioridade.
        Prioritários entram antes dos Normais, respeitando a ordem de chegada dentro do seu grupo.
        """
        prioridade_str = self._converte_prioridade(prioridade)
        novo_paciente = Paciente(nome, idade, prioridade_str)

        # Atualiza contadores
        if prioridade_str == 'P':
            self.total_pacientes_prioritario += 1
        else:
            self.total_pacientes_normal += 1

        if self.inicio is None:
            # Se a fila estiver vazia, o novo paciente é o início e o fim.
            self.inicio = novo_paciente
            self.fim = novo_paciente
            return

        if prioridade_str == 'P':
            # 1. Encontrar o ponto de inserção: o novo P deve vir antes do primeiro N.
            temp = self.inicio
            while temp and temp.prioridade == 'P':
                temp = temp.proximo

            # 2. Inserir ANTES de 'temp'
            if temp is None:
                # Se 'temp' é None, a fila era só de Prioritários, insere no final.
                self.fim.proximo = novo_paciente
                novo_paciente.anterior = self.fim
                self.fim = novo_paciente
            else:
                # Inserção no meio da lista (entre o último P e o primeiro N)
                novo_paciente.proximo = temp
                novo_paciente.anterior = temp.anterior

                if temp.anterior:
                    temp.anterior.proximo = novo_paciente
                else:
                    # Se não tem anterior, é o novo início da fila (primeiro paciente era 'N')
                    self.inicio = novo_paciente
                temp.anterior = novo_paciente

        else:
            # Pacientes normais ('N') vão sempre para o final da fila.
            self.fim.proximo = novo_paciente
            novo_paciente.anterior = self.fim
            self.fim = novo_paciente

    def remover_paciente(self):
        """
        Remove o paciente no início da fila, aplicando a regra de alternância 7:1.
        """
        if self.inicio is None:
            return "A fila está vazia. Não há pacientes para atender."

        paciente_a_remover = None

        # Lógica da alternância 7:1 (Se Normal >= 7*Prioritário E o último chamado foi P)
        proporcao_normal_por_prioritario = 0
        if self.total_pacientes_prioritario > 0:
            proporcao_normal_por_prioritario = self.total_pacientes_normal / self.total_pacientes_prioritario

        # Verifica se deve chamar um paciente normal fora da ordem.
        if proporcao_normal_por_prioritario >= 7 and self.last_served_is_prioritario:

            temp = self.inicio
            # Procura o primeiro paciente NORMAL.
            while temp and temp.prioridade == 'P':
                temp = temp.proximo

            if temp:
                # Chama o primeiro normal para equilibrar a proporção
                paciente_a_remover = temp
                self.total_pacientes_normal -= 1
                self.last_served_is_prioritario = False
            else:
                # Se só há prioritários, chama o próximo prioritário (regra padrão)
                paciente_a_remover = self.inicio
                self.total_pacientes_prioritario -= 1
                self.last_served_is_prioritario = True
        else:
            # Regra padrão: chama o paciente no início da fila (P ou N)
            paciente_a_remover = self.inicio
            if paciente_a_remover.prioridade == 'P':
                self.total_pacientes_prioritario -= 1
                self.last_served_is_prioritario = True
            else:
                self.total_pacientes_normal -= 1
                self.last_served_is_prioritario = False

        # Desconecta o nó da lista (o paciente foi atendido)
        if paciente_a_remover.anterior:
            paciente_a_remover.anterior.proximo = paciente_a_remover.proximo
        else:
            self.inicio = paciente_a_remover.proximo

        if paciente_a_remover.proximo:
            paciente_a_remover.proximo.anterior = paciente_a_remover.anterior
            proximo_a_chamar = paciente_a_remover.proximo.nome
        else:
            self.fim = paciente_a_remover.anterior
            proximo_a_chamar = "Não há mais pacientes na fila."

        return (f"Paciente **{paciente_a_remover.nome}** (Prioridade: {paciente_a_remover.prioridade}) atendido. "
                f"Próximo na fila: **{proximo_a_chamar}**.")

    def alterar_paciente(self, nome_antigo, novo_nome=None, nova_idade=None, nova_prioridade=None):
        """
        Altera os dados do paciente. Se a prioridade mudar, o paciente é reposicionado.
        """
        temp = self.inicio
        while temp:
            if temp.nome.lower() == nome_antigo.lower():

                prioridade_antiga = temp.prioridade
                nova_prioridade_str = self._converte_prioridade(nova_prioridade) if nova_prioridade else prioridade_antiga

                # 1. Altera dados básicos imediatamente
                if novo_nome: temp.nome = novo_nome
                if nova_idade: temp.idade = nova_idade

                # 2. Lida com a mudança de prioridade (Reposicionamento)
                if prioridade_antiga != nova_prioridade_str:

                    # 2a. Ajusta a contagem
                    if prioridade_antiga == 'N':
                        self.total_pacientes_normal -= 1
                        self.total_pacientes_prioritario += 1
                    else:
                        self.total_pacientes_normal += 1
                        self.total_pacientes_prioritario -= 1

                    # 2b. Desconecta o nó da posição antiga
                    if temp.anterior:
                        temp.anterior.proximo = temp.proximo
                    else:
                        self.inicio = temp.proximo

                    if temp.proximo:
                        temp.proximo.anterior = temp.anterior
                    else:
                        self.fim = temp.anterior

                    # 2c. Reinsere o paciente na nova posição correta
                    temp.prioridade = nova_prioridade_str
                    self.adicionar_paciente(temp.nome, temp.idade, temp.prioridade)

                    return f"Dados de **{nome_antigo}** (incluindo prioridade) alterados e **reposicionados** na fila."

                # 3. Se a prioridade não mudou, retorna sucesso na alteração de nome/idade
                return f"Dados do paciente **{nome_antigo}** alterados com sucesso."

            temp = temp.proximo

        return f"Paciente **{nome_antigo}** não encontrado."

    def display(self, left_to_right=True):
        """
        Exibe o status da fila no terminal.
        """
        print("\n" + "=" * 70)
        direction_text = "Início -> Fim (Ordem de Atendimento)" if left_to_right else "Fim -> Início (Ordem Inversa)"
        print(f"Status da Fila ({direction_text}):")
        print("-" * 70)

        temp = self.inicio if left_to_right else self.fim
        separator = " --> " if left_to_right else " <-- "

        output = []
        while temp:
            prioridade_visual = '(P)' if temp.prioridade == 'P' else '(N)'
            output.append(f"[ {temp.nome} ({temp.idade}a) {prioridade_visual} ]")
            temp = temp.proximo if left_to_right else temp.anterior

        print(separator.join(output) if output else "A fila está vazia.")
        print("-" * 70)
        print(f"Resumo: **{self.total_pacientes_prioritario}** Prioritários | **{self.total_pacientes_normal}** Normais")
        print("=" * 70)


# ==============================================================================
# FUNÇÕES AUXILIARES E MONITORAMENTO
# ==============================================================================

def monitorar_memoria(fila):
    """
    Calcula o consumo de memória total (em bytes) da fila e de todos os pacientes.
    """
    # Soma o tamanho do objeto FilaAtendimento + o tamanho de cada objeto Paciente
    tamanho_pacientes = sum(sys.getsizeof(paciente) for paciente in fila)
    return sys.getsizeof(fila) + tamanho_pacientes

def imprimir_monitoramento(operacao, memoria_antes, memoria_depois, resultado_operacao):
    """ Exibe as informações de memória e o resultado da operação de forma limpa. """
    diferenca_memoria = memoria_depois - memoria_antes

    print("\n" + "=" * 50)
    print(f"OPERAÇÃO: {operacao.upper()}")
    print("-" * 50)

    # Se o resultado for uma string de erro ou sucesso, imprime-a.
    print(f"Resultado: {resultado_operacao}")

    print("-" * 50)
    print("Monitoramento de Memória:")
    print(f"  Memória antes: {memoria_antes} bytes")
    print(f"  Memória depois: {memoria_depois} bytes")
    print(f"  Diferença: {diferenca_memoria} bytes")
    print("=" * 50 + "\n")


def carregar_dados_iniciais(fila):
    """ Carrega os 10 pacientes iniciais para iniciar a simulação. """
    pacientes_iniciais = [
        ("Ana", 30, 'P'), ("Bruno", 25, 'N'), ("Carlos", 65, 'P'),
        ("Diana", 45, 'N'), ("Eduardo", 72, 'P'), ("Fernanda", 33, 'N'),
        ("Gustavo", 58, 'P'), ("Helena", 29, 'N'), ("Igor", 80, 'P'),
        ("Julia", 40, 'N')
    ]
    print("=" * 70)
    print("INICIALIZAÇÃO: Carregando 10 pacientes iniciais na fila.")
    print("=" * 70)

    for nome, idade, prioridade in pacientes_iniciais:
        memoria_antes = monitorar_memoria(fila)
        fila.adicionar_paciente(nome, idade, prioridade)
        memoria_depois = monitorar_memoria(fila)

        imprimir_monitoramento(f"Adicionar {nome}", memoria_antes, memoria_depois, f"Paciente {nome} adicionado.")

    fila.display()


# ==============================================================================
# MODO INTERATIVO
# ==============================================================================
def iniciar_modo_interativo(fila):
    print("\n" + "=" * 50)
    print("        MODO INTERATIVO: CONSULTÓRIO MÉDICO")
    print("=" * 50)

    def exibir_help():
        print("\n" + "=" * 50)
        print("          COMANDOS DISPONÍVEIS (MENU AJUDA)")
        print("=" * 50)
        print("1. **add** (Incluir novo paciente na fila)")
        print("   Ex: **add Maria 45 P**")
        print("   *Prioridade:* **P** (Prioritário) ou **N** (Normal)")
        print("-" * 50)
        print("2. **chamar** (Atender e remover o próximo paciente)")
        print("   Comando: **chamar**")
        print("-" * 50)
        print("3. **editar** (Alterar dados de um paciente)")
        print("   Ex: **editar João NovoNome 40 P**")
        print("   *Dica:* Para manter um dado, use o traço **-**")
        print("   Ex: **editar João - - P** (Muda apenas a Prioridade de João)")
        print("-" * 50)
        print("4. **visualizar** (Exibe a fila na ordem de atendimento)")
        print("   Comando: **visualizar**")
        print("-" * 50)
        print("5. **visualizar_inv** (Exibe a fila em ordem inversa)")
        print("   Comando: **visualizar_inv**")
        print("-" * 50)
        print("6. **help** (Mostra este menu de ajuda)")
        print("   Comando: **help**")
        print("-" * 50)
        print("7. **sair** (Finaliza o programa)")
        print("   Comando: **sair**")
        print("=" * 50 + "\n")

    exibir_help()

    while True:
        try:
            comando = input("Consultório> ").strip().split()
            if not comando: continue

            acao = comando[0].lower()

            if acao == 'add':
                if len(comando) < 4:
                    print("Erro: Comando 'add' requer Nome, Idade e Prioridade (Ex: add João 35 P).")
                    continue
                nome, prioridade = comando[1], comando[3]

                try: idade = int(comando[2])
                except ValueError:
                    print(f"Erro: A idade '{comando[2]}' não é um número válido.")
                    continue

                memoria_antes = monitorar_memoria(fila)
                fila.adicionar_paciente(nome, idade, prioridade)
                memoria_depois = monitorar_memoria(fila)
                imprimir_monitoramento(f"Adicionar {nome}", memoria_antes, memoria_depois, f"Paciente {nome} adicionado.")

            elif acao == 'chamar':
                memoria_antes = monitorar_memoria(fila)
                resultado = fila.remover_paciente()
                memoria_depois = monitorar_memoria(fila)
                imprimir_monitoramento("Atendimento/Remoção", memoria_antes, memoria_depois, resultado)

            elif acao == 'editar':
                if len(comando) < 2:
                    print("Erro: Comando 'editar' requer pelo menos o nome do paciente a ser alterado.")
                    continue

                nome_antigo = comando[1]
                novo_nome = comando[2] if len(comando) > 2 and comando[2] != '-' else None

                nova_idade = None
                if len(comando) > 3 and comando[3] != '-':
                    try:
                        nova_idade = int(comando[3])
                    except ValueError:
                        print("Erro: A nova idade deve ser um número inteiro ou '-'.")
                        continue

                nova_prioridade = comando[4] if len(comando) > 4 and comando[4] != '-' else None

                memoria_antes = monitorar_memoria(fila)
                resultado = fila.alterar_paciente(nome_antigo, novo_nome, nova_idade, nova_prioridade)
                memoria_depois = monitorar_memoria(fila)
                imprimir_monitoramento(f"Alterar {nome_antigo}", memoria_antes, memoria_depois, resultado)

            elif acao == 'visualizar':
                fila.display(left_to_right=True)

            elif acao == 'visualizar_inv':
                fila.display(left_to_right=False)

            elif acao == 'sair':
                print("\nSistema encerrado. Obrigado por utilizar a Fila de Atendimento.")
                break

            elif acao == 'help':
                exibir_help()

            else:
                print(f"Comando '{acao}' não reconhecido. Digite 'help' para ver os comandos.")

        except Exception as e:
            print(f"Ocorreu um erro inesperado: {e}. Por favor, tente novamente ou digite 'sair'.")

# ==============================================================================
# PONTO DE ENTRADA DO PROGRAMA
# ==============================================================================
if __name__ == "__main__":
    fila_hospitalar = FilaAtendimento()

    carregar_dados_iniciais(fila_hospitalar)

    iniciar_modo_interativo(fila_hospitalar)