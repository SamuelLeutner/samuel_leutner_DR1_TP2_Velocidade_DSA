# Lista de Exercícios TP2 

## 1. Otimização de Código Quadrático com Hash Table

### Introdução

Soluções com custo quadrático frequentemente surgem de implementações diretas baseadas em comparações repetidas. Embora funcionais, essas abordagens não escalam e se tornam inviáveis em cenários reais. Um passo essencial na formação em Ciência da Computação é aprender a identificar esses padrões e substituí-los por soluções mais eficientes, explorando estruturas de dados adequadas. Neste exercício, você irá comparar duas abordagens para o mesmo problema, evidenciando o impacto direto da escolha da estrutura de dados na eficiência algorítmica.

### Tarefa

* Implemente uma função que encontre o maior número único de uma lista utilizando dois laços aninhados.
* Instrumente o código para contar o número de comparações realizadas.
* Reescreva a função utilizando uma hash table, garantindo complexidade $O(N)$.
* Instrumente a versão otimizada para contabilizar acessos à estrutura.
* Execute ambas as versões com listas de tamanhos distintos e compare os resultados.

---

## 2. Interseção de Arrays em Tempo Linear

### Introdução

Operações de interseção são recorrentes em validação de dados, sincronização de registros e cruzamento de informações. Embora uma solução baseada em laços aninhados seja simples, ela impõe um custo elevado. O uso de uma estrutura de acesso direto permite reduzir significativamente esse custo. Neste exercício, você deverá construir uma solução eficiente sem recorrer a abstrações prontas da linguagem.

### Tarefa

* Implemente uma função que receba dois arrays e retorne seus elementos em comum.
* Não utilize funções prontas de interseção.
* Utilize uma hash table para armazenar os elementos do primeiro array.
* Garanta complexidade $O(N)$ em relação ao total de elementos processados.
* Valide a solução com arrays de grande tamanho.

---

## 3. Detecção do Primeiro Valor Duplicado

### Introdução

Em sistemas de processamento sequencial, a ordem dos dados pode ser tão importante quanto seu conteúdo. Identificar o primeiro valor duplicado exige uma solução que preserve a ordem de leitura e evite reprocessamentos. Este exercício reforça o uso de estruturas auxiliares para garantir eficiência e previsibilidade.

### Tarefa

* Implemente uma função que receba um array de strings e retorne o primeiro valor duplicado encontrado.
* Considere que existe exatamente um par duplicado.
* Utilize uma hash table para controlar os elementos já processados.
* Garanta execução em $O(N)$.
* Teste com diferentes entradas.

---

## 4. Letra Ausente do Alfabeto

### Introdução

Problemas de cobertura e validação são comuns em processamento textual. Identificar elementos ausentes exige controle explícito de presença, evitando soluções redundantes. Neste exercício, você irá trabalhar com normalização de dados e marcação eficiente de ocorrências.

### Tarefa

* Implemente uma função que identifique a letra ausente do alfabeto em uma string.
* Considere apenas letras de 'a' a 'z'.
* Ignore maiúsculas, espaços, números e pontuação.
* Utilize uma estrutura auxiliar para marcar presença.
* Descreva a complexidade do algoritmo em termos de Big O.

---

## 5. Primeiro Caractere Não Repetido

### Introdução

A identificação de elementos únicos mantendo a ordem original é um problema frequente em validação e limpeza de dados. Uma solução eficiente exige separar contagem e verificação, sem múltiplas varreduras desnecessárias. Neste exercício, você irá estruturar essa lógica de forma clara e eficiente.

### Tarefa

* Implemente uma função que retorne o primeiro caractere não repetido de uma string.
* Realize a contagem de frequência dos caracteres.
* Preserve a ordem original na verificação.
* Garanta complexidade $O(N)$.
* Teste com diferentes exemplos.

---

## 6. Implementação e Análise do Selection Sort

### Introdução

O Selection Sort é um algoritmo simples que permite visualizar claramente o impacto de laços aninhados no custo computacional. Embora não seja eficiente para grandes volumes, ele é uma ferramenta importante para análise e comparação de algoritmos.

### Tarefa

* Implemente o algoritmo Selection Sort sem utilizar funções prontas.
* Instrumente o código para contar comparações e trocas.
* Execute o algoritmo com listas em diferentes estados iniciais.
* Registre os resultados obtidos.
* Classifique a complexidade do algoritmo usando Big O.

---

## 7. Implementação e Análise do Insertion Sort

### Introdução

O Insertion Sort apresenta comportamento variável conforme o estado inicial dos dados, sendo eficiente em listas quase ordenadas. Compreender esse comportamento é essencial para avaliar algoritmos em cenários reais.

### Tarefa

* Implemente o algoritmo Insertion Sort em Python.
* Instrumente o código para contar comparações e deslocamentos.
* Teste com listas quase ordenadas e listas invertidas.
* Compare os resultados obtidos.
* Descreva o custo computacional no melhor e no pior caso.

---

## 8. Escolha entre Pilha e Fila

### Introdução

A escolha correta da estrutura de dados impacta diretamente o comportamento do sistema. Pilhas e filas impõem regras distintas de acesso, e a decisão entre elas deve ser técnica e justificada.

### Tarefa

* Analise um sistema que atende solicitações estritamente na ordem de chegada.
* Escolha entre pilha ou fila.
* Justifique tecnicamente sua escolha.
* Descreva as operações envolvidas.
* Registre a justificativa no notebook.

---

> **Nota sobre uso de Programação Orientada a Objetos (OO)**
> Nos Exercícios 9 e 10, o uso de Programação Orientada a Objetos (OO) não é obrigatório, mas é fortemente recomendado. Independentemente do paradigma adotado, o aluno precisa resolver explicitamente o problema de persistência de estado da estrutura de dados. Pilhas e filas mantêm informações internas que evoluem ao longo do tempo (array de armazenamento, índices, tamanho, capacidade), e essas informações não podem ser recriadas a cada operação.
> O uso de classes facilita essa persistência ao encapsular estado e comportamento em uma única unidade, tornando o código mais claro, modular e previsível. Caso o aluno opte por uma abordagem não orientada a objetos, deverá demonstrar de forma igualmente clara e correta como o estado da pilha ou fila é mantido e atualizado entre as operações, sem perda de informação.

---

## 9. Implementação de Pilha com Controle de Erros

### Introdução

Uma implementação robusta deve tratar corretamente situações de uso indevido. Neste exercício, você irá construir uma pilha com capacidade fixa, incluindo tratamento explícito de erro.

### Tarefa

* Implemente uma classe `Stack` baseada em array.
* Trate explicitamente overflow (inserção em pilha cheia).
* Trate explicitamente underflow (remoção em pilha vazia).
* Demonstre o funcionamento com uma sequência de operações.
* Registre o estado interno após cada etapa.

---

## 10. Implementação de Fila com Ponteiros

### Introdução

Filas são fundamentais para modelar processamento sequencial. Uma implementação correta exige controle explícito de índices e tamanho.

### Tarefa

* Implemente uma classe `Queue` com capacidade fixa.
* Utilize ponteiros para controlar início e fim.
* Execute operações de inserção e remoção.
* Demonstre o estado interno após cada operação.
* Valide o comportamento FIFO.

---

## 11. Reversão de String Utilizando Pilha

### Introdução

Problemas simples podem reforçar o uso correto de estruturas de dados. A reversão de strings é um exemplo clássico de aplicação de pilhas.

### Tarefa

* Implemente uma função que inverta uma string utilizando uma pilha.
* Não utilize slicing ou funções prontas de reversão.
* Empilhe e desempilhe explicitamente os caracteres.
* Teste com diferentes strings.
* Apresente evidências da execução.

---

## 12. Análise de Funções Hash e Distribuição

### Introdução

A eficiência de uma hash table depende diretamente da qualidade da função hash. Funções mal distribuídas geram colisões e degradam o desempenho das operações. Neste exercício, você irá analisar criticamente diferentes funções hash simples, avaliando seu impacto na distribuição das chaves.

### Funções hash fornecidas

Considere uma tabela hash de tamanho fixo $M = 10$ e as seguintes funções hash para chaves inteiras não negativas $k$:

* $h_1(k) = k \pmod{10}$
* $h_2(k) = (k \times 7) \pmod{10}$
* $h_3(k) = (k^2) \pmod{10}$

### Tarefa

* Analise as funções hash fornecidas considerando uma tabela de tamanho fixo.
* Avalie a distribuição gerada para diferentes conjuntos de chaves.
* Identifique as funções com maior risco de colisão.
* Justifique suas conclusões tecnicamente.
* Registre a análise em Markdown.

> **Observações**
> * Não implemente uma hash table completa.
> * O foco do exercício é a qualidade da função hash e sua distribuição.
> * A clareza da análise faz parte da avaliação.
