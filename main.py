import time
import random
import string


# 1. Otimização de Código Quadrático
def maior_unico_quadratico(lista):
    comparacoes = 0
    maior = float("-inf")
    for i in range(len(lista)):
        unico = True
        for j in range(len(lista)):
            comparacoes += 1
            if i != j and lista[i] == lista[j]:
                unico = False
                break
        if unico and lista[i] > maior:
            maior = lista[i]
    return maior if maior != float("-inf") else None, comparacoes


def maior_unico_linear(lista):
    acessos = 0
    contagem = {}
    for num in lista:
        acessos += 1
        contagem[num] = contagem.get(num, 0) + 1

    maior = float("-inf")
    for num, freq in contagem.items():
        acessos += 1
        if freq == 1 and num > maior:
            maior = num
    return maior if maior != float("-inf") else None, acessos


# 2. Interseção de Arrays em Tempo Linear
def intersecao_linear(arr1, arr2):
    hash_table = {}
    intersecao = []

    for item in arr1:
        hash_table[item] = True

    for item in arr2:
        if item in hash_table and hash_table[item]:
            intersecao.append(item)
            hash_table[item] = False  # Evita duplicatas

    return intersecao


# 3. Detecção do Primeiro Valor Duplicado
def primeiro_duplicado(arr):
    vistos = set()
    for item in arr:
        if item in vistos:
            return item
        vistos.add(item)
    return None


# 4. Letra Ausente do Alfabeto
def letra_ausente(texto):
    alfabeto = set(string.ascii_lowercase)
    # O(N) para varrer a string
    letras_presentes = set(c.lower() for c in texto if c.isalpha())
    return list(alfabeto - letras_presentes)


# 5. Primeiro Caractere Não Repetido
def primeiro_nao_repetido(texto):
    contagem = {}
    for char in texto:
        contagem[char] = contagem.get(char, 0) + 1

    for char in texto:
        if contagem[char] == 1:
            return char
    return None


# 6. Selection Sort
def selection_sort(lista):
    comparacoes = 0
    trocas = 0
    n = len(lista)

    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            comparacoes += 1
            if lista[j] < lista[min_idx]:
                min_idx = j
        if min_idx != i:
            lista[i], lista[min_idx] = lista[min_idx], lista[i]
            trocas += 1

    return lista, comparacoes, trocas


# 7. Insertion Sort
def insertion_sort(lista):
    comparacoes = 0
    deslocamentos = 0
    n = len(lista)

    for i in range(1, n):
        chave = lista[i]
        j = i - 1

        while j >= 0:
            comparacoes += 1
            if lista[j] > chave:
                lista[j + 1] = lista[j]
                deslocamentos += 1
                j -= 1
            else:
                break
        lista[j + 1] = chave

    return lista, comparacoes, deslocamentos


# 8. Escolha entre Pilha e Fila (Justificativa)
def justificativa_q8():
    return """
    [Q8] ESCOLHA: FILA (Queue)
    Justificativa: Um sistema que atende solicitações estritamente na ordem 
    de chegada obedece ao princípio FIFO (First-In, First-Out). O primeiro 
    processo a chegar deve ser o primeiro a ser atendido. Uma Pilha (LIFO) 
    inverteria essa ordem, quebrando a regra de negócio do sistema.
    Operações envolvidas: Enqueue (inserção no final) e Dequeue (remoção do início).
    """


# 9. Pilha com Controle de Erros (Stack)
class Stack:
    def __init__(self, capacidade):
        self.capacidade = capacidade
        self.pilha = []

    def push(self, item):
        if len(self.pilha) >= self.capacidade:
            print(
                f" [Stack] Erro Overflow: Pilha cheia. Não é possível inserir '{item}'."
            )
            return False
        self.pilha.append(item)
        return True

    def pop(self):
        if not self.pilha:
            print(" [Stack] Erro Underflow: A pilha já está vazia.")
            return None
        return self.pilha.pop()

    def __str__(self):
        return f"Estado da Pilha (Topo à direita): {self.pilha}"


# 10. Fila com Ponteiros (Queue)
class Queue:
    def __init__(self, capacidade):
        self.capacidade = capacidade
        self.fila = [None] * capacidade
        self.inicio = 0
        self.fim = -1
        self.tamanho = 0

    def enqueue(self, item):
        if self.tamanho == self.capacidade:
            print(f" [Queue] Erro: Fila cheia. Não foi possível inserir '{item}'.")
            return False
        self.fim = (self.fim + 1) % self.capacidade  # Ponteiro circular
        self.fila[self.fim] = item
        self.tamanho += 1
        return True

    def dequeue(self):
        if self.tamanho == 0:
            print(" [Queue] Erro: Fila vazia.")
            return None
        item = self.fila[self.inicio]
        self.fila[self.inicio] = None
        self.inicio = (self.inicio + 1) % self.capacidade  # Ponteiro circular
        self.tamanho -= 1
        return item

    def __str__(self):
        if self.tamanho == 0:
            return "Estado da Fila: []"
        elementos = [(self.inicio + i) % self.capacidade for i in range(self.tamanho)]
        valores = [self.fila[idx] for idx in elementos]
        return f"Estado da Fila (Início -> Fim): {valores}"


# 11. Reversão de String Utilizando Pilha
def reverter_string(texto):
    pilha = Stack(len(texto))
    # Empilhar explicitamente (Push)
    for char in texto:
        pilha.push(char)

    texto_revertido = ""
    # Desempilhar explicitamente (Pop)
    for _ in range(len(texto)):
        texto_revertido += pilha.pop()

    return texto_revertido


# 12. Análise de Funções Hash e Distribuição
def analise_hash_q12():
    return """
    [Q12] ANÁLISE DAS FUNÇÕES HASH (Tabela M=10)
    
    1. h1(k) = k mod 10: 
       Extrai o último dígito. Boa se os dados forem bem distribuídos, mas 
       arriscada se os dados tiverem padrões (ex: múltiplos de 10).
       
    2. h2(k) = (k * 7) mod 10: 
       MELHOR OPÇÃO. Multiplicar por um número primo (7) ajuda a "quebrar" 
       padrões nos dados originais, espalhando os resultados de forma mais 
       uniforme pelos 10 espaços da tabela.
       
    3. h3(k) = (k^2) mod 10: 
       PÉSSIMA OPÇÃO. Quadrados perfeitos terminam apenas em 0, 1, 4, 5, 6 e 9. 
       Isso significa que os índices 2, 3, 7 e 8 da tabela NUNCA serão usados.
       Desperdiça 40% da memória e aumenta drasticamente as colisões.
    """


# EXECUÇÃO E TESTES (MAIN)
if __name__ == "__main__":
    print("--- Q1: Otimização Quadrático vs Linear ---")
    lista_q1 = [random.randint(1, 100) for _ in range(500)]
    _, comp = maior_unico_quadratico(lista_q1)
    _, aces = maior_unico_linear(lista_q1)
    print(f"Lista de 500 itens -> Comparações O(N^2): {comp} | Acessos O(N): {aces}")

    print("\n--- Q2: Interseção de Arrays O(N) ---")
    print(f"Interseção: {intersecao_linear([1, 2, 3, 4], [3, 4, 5, 6])}")

    print("\n--- Q3: Primeiro Duplicado ---")
    print(f"Duplicado: {primeiro_duplicado(['a', 'b', 'c', 'b', 'd'])}")

    print("\n--- Q4: Letra Ausente do Alfabeto ---")
    print(f"Ausentes: {letra_ausente('The quick brown fox jumps over the lazy do')}")

    print("\n--- Q5: Primeiro Caractere Não Repetido ---")
    print(f"Caractere: {primeiro_nao_repetido('engenharia')}")

    print("\n--- Q6: Selection Sort ---")
    l_sel, c_sel, t_sel = selection_sort([64, 25, 12, 22, 11])
    print(f"Ordenado: {l_sel} | Comparações: {c_sel} | Trocas: {t_sel}")

    print("\n--- Q7: Insertion Sort ---")
    l_ins, c_ins, d_ins = insertion_sort([6, 5, 4, 3, 2, 1])
    print(
        f"Lista Invertida -> Ordenado: {l_ins} | Comp: {c_ins} | Deslocamentos: {d_ins}"
    )

    print("\n--- Q8: Escolha entre Pilha e Fila ---")
    print(justificativa_q8())

    print("--- Q9: Pilha com Controle de Erros ---")
    pilha = Stack(3)
    pilha.push("A")
    print(pilha)
    pilha.push("B")
    print(pilha)
    pilha.push("C")
    print(pilha)
    pilha.push("D")  # Vai forçar erro Overflow
    pilha.pop()
    print(pilha)

    print("\n--- Q10: Fila com Ponteiros ---")
    fila = Queue(3)
    fila.enqueue("Job1")
    print(fila)
    fila.enqueue("Job2")
    print(fila)
    fila.dequeue()
    print(fila)
    fila.enqueue("Job3")
    print(fila)
    fila.enqueue("Job4")
    print(fila)  # Ponteiro circular em ação
    fila.enqueue("Job5")  # Vai forçar erro

    print("\n--- Q11: Reversão de String Utilizando Pilha ---")
    print(
        f"Original: 'Desenvolvimento' -> Revertido: '{reverter_string('Desenvolvimento')}'"
    )

    print("\n--- Q12: Análise de Funções Hash ---")
    print(analise_hash_q12())
