# SCALE — Foundations of Intelligence Compression and Amplification

[Checkpoint III · descoberta autônoma, resultados e MIAT 0.3](III/README.md)

[Checkpoint II · relatório consolidado, provas e experimentos](II/README.md)

## Arquivo do primeiro ciclo

Checkpoint científico 01 · exploração teórica e piloto simbólico

**O resultado central é condicional.** Quando estratégias precificam de forma diferente um mesmo conjunto de derivações, certificados nos extremos limitam simultaneamente o erro de todas as estratégias intermediárias. Com variação de inclinações W em domínio unitário, a bisseção adaptativa garante erro uniforme ε com O(1+√(W/ε)) consultas. A ordem é necessária no modelo de testemunhas consultadas. Isso não demonstra amplificação de um LLM.

## Registro de investigação

|Linha|Estado e documento|
|---|---|
|Fontes e lacunas|[Revisão parcial](revisao.md), [18 registros primários](fontes.md), [40 resultados de busca](busca.md)|
|3.8|[S1 e S2, provas, algoritmo e limites](superposicao.md). Demonstrados sob hipóteses explícitas. Prioridade desconhecida|
|3.4|[C1–C4](competencia.md). Constante condicional, extensão a densidades e taxa dimensional demonstradas. Universalidade refutada|
|3.1–3.3 e 3.5–3.7|[Seis relatórios](linhas.md). Resultados clássicos derivados, aplicações candidatas e contraexemplos|
|3.9|[Intuição e Model 7](intuicao.md). Episódio indeterminado, critério algébrico demonstrado|
|Integração|[MIAT e protocolo A–E](miat.md). Dualidade finita demonstrada, equivalência multiagente não testada|

## Experimento E1

Python 3.12 padrão, sem otimizações que desativem assert. Executar no diretório do projeto.

    python checks.py
    python bench.py > replicacao.csv

[Dados brutos](results.csv) · [ambiente](system.txt) · [benchmark](bench.py) · [checagens](checks.py). Cada DAG tem 401 vértices e 2.000 arestas. Consultas x=0…n−1. Mediana de cinco execuções por semente e depois mediana entre sementes 0,1,2 em ms. Dense é determinístico e repetido. Os três geradores foram escolhidos para revelar regimes, não amostrados de provas reais.

|Regime|n|Separado|Varredura|Bisseção|Interseção|
|---|---:|---:|---:|---:|---:|
|Estável|10|5,593|0,476|1,148|1,149|
|Misto|10|6,418|6,163|6,403|6,505|
|Denso|10|5,524|6,398|5,638|5,442|
|Estável|128|77,435|1,017|1,743|1,876|
|Misto|128|83,197|62,339|60,122|45,778|
|Denso|128|75,264|84,278|74,419|75,631|

A varredura mantém a árvore inteira enquanto todas as desigualdades locais permanecem válidas. A interseção acompanha apenas o ótimo terminal. No misto com 128 itens exigiu 65, 69 e 73 buscas contra 108, 107 e 118 varreduras. O ganho de 1,36× sobre a varredura em tempo mediano desapareceu no misto pequeno. No estável a varredura clássica é melhor. No denso a decisão na camada j muda em x=j−1/2 e todas as consultas exigiram busca nos quatro métodos. A hipótese de vantagem uniforme está refutada.

Tempos incluem alocação interna, seleção, verificação de desigualdades, reconstrução e conferência de caminhos. A varredura funde otimização e checagem, as outras repetem a passagem de validação. Desempates podem diferir. Todas as saídas tiveram custos iguais à referência. Entrada comum já em memória, geração, validação cruzada entre métodos e escrita CSV excluídas. Pico incremental Python por tracemalloc em execução separada, sem RSS nem memória da entrada. Zero treino, tokens e chamadas a modelos no benchmark. Ordem fixa e três sementes impedem conclusão robusta de desempenho. Comparar futuramente com implementação vetorizada e enumeração paramétrica completa.

E2 verificou com frações exatas centros e bordas de C1 até K=32 e 500 envoltórias com 1.500 testes adaptativos discretos. A primeira execução falhou porque zero inteiro induziu divisão flutuante. Corrigido para zero racional. Os testes não substituem as provas.

## Próximo checkpoint e transferência

1. Prioridade bibliográfica de S1–S2 e C1–C3 permanece aberta. Confrontar limites com aproximação convexa adaptativa e quantização em ordem convexa. Obter fonte primária do Model 7.
2. Hipótese nova a testar — escolher consultas por massa de obrigações ainda ambíguas reduz custo de descoberta sob limite de prova. Comparar com maior vão, cruzamento e varredura em hipergrafos de derivações compartilhadas com lemas complementares. Refutar se verificação e construção do grafo eliminarem a economia.
3. Investigar quando a fronteira de renormalização preserva as alternativas necessárias para S1 e quando o custo de reconhecer uma interface inédita excede o de busca direta. Testar transferência fora da distribuição antes de A–E.
4. Para HORIZON considerar futuramente apenas medição de custo e certificados em subproblemas com estrutura afim comprovada. Rejeitar fusão por similaridade textual sem teste de congruência. Nenhuma modificação ou integração efetuada.

Investigações e auditorias sequenciais por uma única instância. Sem Lean. Sem validação com Astra ou dez instâncias. A revisão ainda não cobre toda a literatura e nenhum resultado tem prioridade científica estabelecida.
