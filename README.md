🏥 Gerenciador Inteligente de Fila de Atendimento Hospitalar
💡 Sobre o Projeto
Este projeto é uma simulação de um sistema de gerenciamento de filas de atendimento (Triagem) usando uma Lista Duplamente Encadeada em Python. Nosso objetivo principal é garantir que o atendimento seja justo, eficiente e siga regras de negócio específicas para equilibrar a espera de pacientes Prioritários e Normais.

A Lista Duplamente Encadeada foi escolhida por sua eficiência em lidar com inserções no meio da lista (necessário para os pacientes Prioritários) e remoções no início (o atendimento).

🚀 Funcionalidades Principais
O sistema foi construído para ser interativo e transparente, focando em três pilares:

Priorização por Grupo: Pacientes Prioritários (P) sempre são atendidos antes dos pacientes Normais (N). Dentro de cada grupo, a ordem de chegada é respeitada.

Regra de Alternância 7:1: Esta é a regra de negócio mais importante. Para evitar que os pacientes Normais esperem demais, o sistema verifica uma proporção: se houver 7 ou mais pacientes Normais para cada Prioritário na fila, e se o último paciente atendido foi Prioritário, o sistema chamará o primeiro paciente Normal para "equilibrar" a fila.

Monitoramento de Memória: A cada operação (adicionar, remover, alterar), o sistema exibe o consumo de memória antes e depois, demonstrando de forma clara o custo de memória da manipulação da lista.

🛠️ Estrutura de Dados e Operações
O projeto utiliza duas classes principais:

Paciente (O Nó)
Representa cada pessoa na fila. É um nó com ponteiros para o proximo e o anterior, definindo a natureza Duplamente Encadeada da lista. Armazena:

nome

idade

prioridade (P ou N)

FilaAtendimento (O Gerenciador)
É a classe que mantém o inicio e o fim da fila, e contém toda a lógica de negócio.

Operação	Descrição	Otimização Chave
adicionar_paciente	Insere um novo paciente. Prioritários são inseridos após o último Prioritário da fila (ou no início, se a fila for de Normais). Normais vão sempre para o final.	Garante a separação correta dos grupos (P e N) com poucas verificações.
remover_paciente	Atende e remove o primeiro paciente. Contém a complexa lógica de verificação e aplicação da Regra 7:1.	Implementa a regra 7:1 de forma clara, priorizando a estabilidade da fila.
alterar_paciente	Altera nome, idade ou prioridade. Se a prioridade mudar, o paciente é desconectado da sua posição e reinserido usando a lógica de adicionar_paciente para garantir o novo posicionamento correto.	Evita ifs aninhados no reposicionamento, utilizando a função adicionar_paciente já testada.

Exportar para as Planilhas
💻 Como Rodar o Programa (Modo Interativo)
O código possui um Modo Interativo (iniciar_modo_interativo) que permite simular as operações diretamente no terminal.
O sistema irá primeiro carregar 10 pacientes iniciais para criar uma fila de teste, e então apresentará o menu interativo com os comandos:

Comando	Exemplo de Uso	Função
add	add José 50 P	Inclui um novo paciente na fila.
chamar	Remove o paciente no início para atendimento (aplica a regra 7:1).
editar José NovoNome - N	Altera dados de José. O traço (-) mantém o dado antigo.
visualizar Exibe a fila na ordem de atendimento.
sair	Finaliza o programa.
