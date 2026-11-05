# Atividade 07 — Algoritmo do Banqueiro

**Disciplina:** Sistemas Operacionais  
**Aluno:** João Guilherme dos Santos Leão

## 1. Objetivo

Executar o Algoritmo do Banqueiro, utilizado em Sistemas Operacionais para gerenciar a alocação de recursos entre processos, verificando se o sistema permanece em um estado seguro e evitando situações que possam levar a deadlocks.

## 2. Implementação

O simulador foi desenvolvido em Python, utilizando cinco processos (P0, P1, P2, P3 e P4) e três tipos de recursos (R0, R1 e R2).

O algoritmo utiliza:
- **Allocation:** matriz de recursos atualmente alocados.
- **Max:** matriz de necessidades máximas declaradas.
- **Need:** quantidade de recursos que cada processo ainda necessita.
- **Available:** vetor de recursos disponíveis no sistema.
- **Work:** vetor utilizado durante a verificação de segurança.

## 3. Testes realizados

### Teste 1 — Estado inicial

Exibição dos recursos totais, disponíveis, alocados e das necessidades de cada processo.

**Resultado:** o sistema inicia com o vetor de recursos disponíveis `[3, 3, 2]`.

### Teste 2 — Verificação do estado seguro

Execução do algoritmo para verificar se existe uma sequência na qual todos os processos possam concluir suas operações.

**Resultado:** o sistema encontra-se em estado seguro, com a seguinte sequência:

`P1 → P3 → P0 → P2 → P4`

### Teste 3 — Solicitação segura de P1

O processo P1 solicita o vetor de recursos `[1, 0, 2]`.

**Resultado:** a solicitação é concedida, pois respeita a necessidade restante, existe disponibilidade suficiente e o estado resultante continua seguro.

### Teste 4 — Solicitação de P4

O processo P4 solicita o vetor de recursos `[3, 3, 0]`.

**Resultado:** a solicitação é negada porque a quantidade solicitada do recurso R0 é superior à quantidade disponível naquele momento.

## 4. Estrutura dos arquivos

```text
atividade-07/
├── bankers_algorithm.py
├── relatorio.pdf
├── saida_execucao.txt
├── README.md
└── evidencias/
    ├── teste-01.png
    ├── teste-02.png
    ├── teste-03.png
    └── teste-04.png
```

## 5. Como executar

É necessário ter o Python 3 instalado.

Execute o seguinte comando no terminal, dentro da pasta da atividade:

```bash
python3 bankers_algorithm.py
```

## 6. Evidências

As capturas de tela de cada teste estão disponíveis na pasta `evidencias/`. O relatório completo, contendo as explicações e os registros da execução, está disponível no arquivo `relatorio.pdf`.
