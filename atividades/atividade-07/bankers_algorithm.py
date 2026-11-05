#!/usr/bin/env python3
"""
Simulador do Algoritmo do Banqueiro (Dijkstra).
Atividade 07 - Sistemas Operacionais
Aluno: João Guilherme dos Santos Leão

O algoritmo verifica se o sistema permanece em estado seguro ao alocar
recursos para processos, evitando conceder solicitações que possam levar
a um estado inseguro.
"""

import copy


class BankersAlgorithm:
    def __init__(self, process_names, total_resources, allocation_matrix, max_matrix):
        self.process_names = process_names
        self.num_processes = len(process_names)
        self.num_resources = len(total_resources)
        self.total_resources = list(total_resources)
        self.allocation = copy.deepcopy(allocation_matrix)
        self.max_matrix = copy.deepcopy(max_matrix)

        # Necessidade = Máximo declarado - Alocação atual
        self.need = [
            [self.max_matrix[i][j] - self.allocation[i][j]
             for j in range(self.num_resources)]
            for i in range(self.num_processes)
        ]

        # Disponível = Total existente - Soma dos recursos alocados
        self.available = list(self.total_resources)
        for j in range(self.num_resources):
            allocated_sum = sum(
                self.allocation[i][j] for i in range(self.num_processes)
            )
            self.available[j] -= allocated_sum

    def display_state(self):
        print("=" * 78)
        print("ESTADO ATUAL DO SISTEMA")
        print(f"Aluno: João Guilherme dos Santos Leão")
        print("=" * 78)
        print(f"Recursos Totais (E):      {self.total_resources}")
        print(f"Recursos Disponíveis (A): {self.available}")
        print("-" * 78)
        print(f"{'Processo':<10} | {'Alocado (C)':<15} | {'Máximo (Max)':<15} | {'Necessidade (Need)':<18}")
        print("-" * 78)
        for i in range(self.num_processes):
            print(
                f"{self.process_names[i]:<10} | "
                f"{str(self.allocation[i]):<15} | "
                f"{str(self.max_matrix[i]):<15} | "
                f"{str(self.need[i]):<18}"
            )
        print("=" * 78)

    def is_safe_state(self, verbose=True):
        work = list(self.available)
        finish = [False] * self.num_processes
        safe_sequence = []

        if verbose:
            print("\n[VERIFICAÇÃO DE ESTADO SEGURO]")
            print(f"Vetor de Trabalho Inicial (Work/Disponível): {work}\n")

        step = 1
        while len(safe_sequence) < self.num_processes:
            found_candidate = False
            for i in range(self.num_processes):
                if not finish[i]:
                    can_satisfy = all(
                        self.need[i][j] <= work[j]
                        for j in range(self.num_resources)
                    )
                    if can_satisfy:
                        if verbose:
                            print(f"Passo {step}: {self.process_names[i]} pode ser atendido!")
                            print(f"  Necessidade {self.need[i]} <= Disponível {work}")
                            print(f"  {self.process_names[i]} executa e libera seus recursos alocados: {self.allocation[i]}")

                        for j in range(self.num_resources):
                            work[j] += self.allocation[i][j]

                        finish[i] = True
                        safe_sequence.append(self.process_names[i])
                        found_candidate = True
                        step += 1

                        if verbose:
                            print(f"  Novo Vetor de Trabalho (Work): {work}\n")
                        break

            if not found_candidate:
                if verbose:
                    print("ERRO: Nenhum processo pendente pode ser satisfeito.")
                    print("O SISTEMA ENCONTRA-SE EM UM ESTADO INSEGURO!")
                return False, []

        if verbose:
            print("SUCESSO: O sistema está em um ESTADO SEGURO!")
            print(f"Sequência Segura de Execução: {' -> '.join(safe_sequence)}")
        return True, safe_sequence

    def request_resources(self, process_index, request_vector):
        p_name = self.process_names[process_index]
        print("\n" + "#" * 78)
        print(f"SOLICITAÇÃO DE RECURSOS PELO PROCESSO {p_name}: {request_vector}")
        print("Aluno: João Guilherme dos Santos Leão")
        print("#" * 78)

        for j in range(self.num_resources):
            if request_vector[j] > self.need[process_index][j]:
                print("REQUISIÇÃO NEGADA: solicitação acima da necessidade máxima declarada.")
                print(f"Solicitado: {request_vector[j]} > Necessidade: {self.need[process_index][j]} para R{j}")
                return False

        for j in range(self.num_resources):
            if request_vector[j] > self.available[j]:
                print("PROCESSO BLOQUEADO: recursos disponíveis insuficientes.")
                print(f"Solicitado: {request_vector[j]} > Disponível: {self.available[j]} para R{j}")
                print(f"{p_name} deve aguardar a liberação de recursos.")
                return False

        print("TENTATIVA PROVISÓRIA: recursos disponíveis. Testando alocação...")
        for j in range(self.num_resources):
            self.available[j] -= request_vector[j]
            self.allocation[process_index][j] += request_vector[j]
            self.need[process_index][j] -= request_vector[j]

        is_safe, sequence = self.is_safe_state(verbose=True)

        if is_safe:
            print(f"REQUISIÇÃO CONCEDIDA A {p_name}!")
            print("O estado resultante permanece SEGURO.")
            return True

        print(f"REQUISIÇÃO NEGADA A {p_name}!")
        print("A alocação levaria a um ESTADO INSEGURO. Efetuando rollback...")
        for j in range(self.num_resources):
            self.available[j] += request_vector[j]
            self.allocation[process_index][j] -= request_vector[j]
            self.need[process_index][j] += request_vector[j]
        print("Estado original restaurado. O processo deve aguardar.")
        return False


def create_banker():
    process_names = ["P0", "P1", "P2", "P3", "P4"]
    total_resources = [10, 5, 7]
    allocation = [
        [0, 1, 0],
        [2, 0, 0],
        [3, 0, 2],
        [2, 1, 1],
        [0, 0, 2]
    ]
    max_matrix = [
        [7, 5, 3],
        [3, 2, 2],
        [9, 0, 2],
        [2, 2, 2],
        [4, 3, 3]
    ]
    return BankersAlgorithm(process_names, total_resources, allocation, max_matrix)


def run_demo():
    print("=" * 78)
    print("SIMULAÇÃO DO ALGORITMO DO BANQUEIRO")
    print("Aluno: João Guilherme dos Santos Leão")
    print("Atividade 07 - Sistemas Operacionais")
    print("=" * 78)

    banker = create_banker()

    print("\n[TESTE 1] Exibição do estado inicial")
    banker.display_state()

    print("\n[TESTE 2] Verificação de segurança do estado inicial")
    banker.is_safe_state(verbose=True)

    print("\n[TESTE 3] Solicitação segura de P1: [1, 0, 2]")
    banker.request_resources(process_index=1, request_vector=[1, 0, 2])
    print("\nEstado após a solicitação de P1:")
    banker.display_state()

    print("\n[TESTE 4] Solicitação de P4: [3, 3, 0]")
    banker.request_resources(process_index=4, request_vector=[3, 3, 0])
    print("\nEstado após a solicitação de P4:")
    banker.display_state()


if __name__ == "__main__":
    run_demo()
