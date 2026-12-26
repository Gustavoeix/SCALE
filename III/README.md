# SCALE III · Descoberta autônoma de estruturas

**Principal resultado.** Há situações em que se pode certificar toda a continuação de várias estratégias sem identificar um único operador. Se as saídas obedecem a uma recorrência comum de ordem limitada e cada consulta devolve o próximo termo, o número mínimo de consultas adicionais é a diferença entre o posto de todas as janelas e o das janelas com sucessor já observado. A política que atinge o ótimo não precisa conhecer o posto futuro. Sem a promessa de alinhamento, os testes públicos mostram que a transferência pode acrescentar muito mais erros que acertos.

|Estudo|Resultado e evidência|
|---|---|
|[Descoberta e superposição](descoberta.md)|Demonstrações, alinhamento por operadores, custo ótimo de continuação, contraexemplos|
|[Descoberta sem meta especificada](invariantes.md)|Síntese de uma projeção que gera os invariantes polinomiais de uma classe de mapas|
|[MIAT 0.3](miat3.md)|Competência interativa, descoberta versus reconhecimento, composição, orçamento e diversidade|
|[Auditoria](auditoria.md)|Verificação de I–III, antecedentes, limites e Model 7|
|[Protocolo de LLMs](llm.md)|Preparação de tarefas cegas e avaliação posterior, sem resultados de modelos|

No [ciclo I](../superposicao.md) o recurso comum era uma função de custo paramétrica. No [II](../II/teoria.md), relações entre observáveis fornecidos. Aqui, as funções auxiliares são extraídas da regra de evolução ou ajustadas a partir de exemplos. Ainda é necessário fornecer uma regra simbólica ou um canal de observações e, para transferir entre canais, justificar o alinhamento do tempo. A tradução geral de enunciados naturais permanece aberta.

## Resultados congelados

A primeira versão foi registrada em 9daa3de antes da aquisição dos testes, conforme [protocolo](freeze.md). Ambiente Python 3.12.14, SymPy 1.14.0, Linux CPU. Sem treino, tokens ou chamadas a modelos nos experimentos. Revisão sequencial por uma instância. Sem Lean, sem alteração do HORIZON. Independência dos dados significa separação das etapas de desenvolvimento, não revisão externa nem amostragem iid.

### E5 · Descobrir a representação e compilar a evolução

[Dados](symbols.csv) · [Gerador e controles](symbolic.py) · [Núcleo](core.py) · [Desenvolvimento e validação](development.csv)

Geo, sum4, pell e comb são testes reservados. Fraction e prob mudam as regras e os coeficientes. Escape é o controle negativo de crescimento de grau. As entradas representam respectivamente geometria de escala, somas de quartas potências, norma de Pell, acumulação de uma recorrência de Fibonacci, produto após translação triangular e contraste de duas probabilidades sob mistura. O nome interno fraction não implica denominadores nesse caso. Cada instância positiva tem apresentação original e duas conjugadas afins invertíveis, com permutações implícitas, misturas e translações. As regras são exatas, não exercícios de compreensão textual.

|Caso|Ordem descoberta nas três apresentações|Salto, µs|Recorrência passo a passo, µs|Iteração numérica, µs|
|---|---:|---:|---:|---:|
|geo|1|1459|8318|1876|
|sum4|6|18322|31755|1631|
|pell|1|1473|3562|10464|
|comb|6|13665|54159|938|
|fraction|4|6172|18280|1416|
|prob|1|1935|9842|indisponível|

Tempos da apresentação original no horizonte 2000. Medianas de três execuções por condição. Todos os 18 casos positivos conservaram a ordem e o resultado. O limite de ordem quatro resolveu 12 de 18 no horizonte 12. Escape excedeu o corte de grau, sem afirmar impossibilidade pelo simples corte. Neste caso a impossibilidade linear global decorre separadamente do grau crescente da primeira coordenada.

O salto venceu a recorrência descoberta em 18/18 no horizonte 2000 e em 6/18 no horizonte 12. Contra iteração direta compilada por lambdify com eliminação de subexpressões comuns, venceu em 4/13 e 2/15, respectivamente. Contra substituição simbólica direta no horizonte 12 venceu em 4/18. As comparações numéricas excluem prob para evitar arredondamento, escape e duas variantes densas de geo no horizonte longo por crescimento extremo de coordenadas irrelevantes. O controle numérico original de geo recebeu poda manual da terceira coordenada. NA não é derrota do controle. O controle numérico calcula o valor sem fornecer uma prova universal. A síntese paga também a checagem das identidades. Nenhum tempo inclui uma prova de autoria independente do verificador.

### E6 · Sequências públicas sem garantia estrutural

[Dados](scores.csv) · [Repetição](independent.csv) · [Sumário](summary.txt) · [Avaliador](evaluate.py)

A000001–A000030 da OEIS, grupos consecutivos de cinco, excluída A000017 por não passar a exigência de 24 entradas consecutivas. São 29 séries, quatro comprimentos de prefixo e três configurações de deslocamento e ordem. Uma janela vale um acerto se os seis valores inéditos forem exatos. Os itens se repetem entre janelas. A seleção por identificador é reprodutível e tem viés histórico. Os termos de validação não são prova de identidade. Métodos tentam a menor ordem consistente até oito, sem garantia dessa ordem. Mesmo unicidade no ajuste não prova que a lei continue.

|Método|Certas|Erradas completas|Sem bloco completo|µs por grupo, mediana|
|---|---:|---:|---:|---:|
|Diferenças finitas|25|29|294|14|
|Ajuste individual|45|162|141|2668|
|Operador comum, exigir coeficientes únicos|11|47|290|1814|
|Operador comum, exigir só previsão determinada na ordem ajustada|19|50|279|1962|
|Operador comum, completar parâmetros livres com zero|20|115|213|1985|
|Transferência por pares sem conflito|48|205|95|8305|
|Transferência a partir de um líder|0|0|348|2338|

As duas execuções coincidiram em todas as colunas não temporais e não relacionadas à memória. A transferência por pares recuperou três janelas apenas no comprimento 3, acrescentando 43 erros completos no total. O ajuste conjunto ganhou do individual no painel polinomial dirigido (40 contra 30 em 60), mas diferenças finitas acertaram 45. Na mistura dirigida o ajuste conjunto não completou nenhum dos 72 blocos. O controle Fibonacci/Lucas foi usado em desenvolvimento e não integra a conclusão de generalização.

### E7 · Confirmação após a falha de transferência

O [segundo congelamento](freeze2.md), 38007a2, antecedeu a aquisição de A000061–A000085. A000066 foi excluída pela mesma regra de dados. Três prefixos por série e nenhuma seleção posterior de casos. O teste gate retém internamente dois termos por série, testa hipóteses individuais e de pares e só responde quando as previsões completas validadas concordam. Este desenho não isola a contribuição dos pares da contribuição da retenção interna.

|Método|Certas|Erradas completas|Abstenções|Acertos menos erros|µs por grupo|
|---|---:|---:|---:|---:|---:|
|SymPy find_simple_recurrence_vector|7|8|57|−1|611|
|Individual|10|39|23|−29|3869|
|Pares|12|46|14|−34|8506|
|Gate|9|1|62|8|18896|

A hipótese de utilidade melhor sob penalidade simétrica recebeu apoio descritivo neste painel. O preço foi cobertura de apenas 10/72. Não usar a taxa condicional de 9/10 como taxa de resolução. O primeiro ensaio parou por IndexError dentro do SymPy. A única correção pós-congelamento em confirm.py converte essa exceção em abstenção, preservando [registro](errors.log). A comparação com SymPy é afetada por essa falha. [Resultados completos](confirm.csv).

## Explorações separadas e resultados negativos

* [Continuação ativa](active.py). Em 100 casos com promessa verdadeira, foram pagas 38 leituras adicionais no total. Trinta casos terminaram sem identificar coeficientes únicos. Apenas um avanço gratuito antes de uma leitura foi observado. Os testes conferem o posto por geração independente dos termos. Não medem economia de CPU.
* [Fusão de operadores](alignment.py). Foram produzidos seis operadores a partir de modelos de área, palavras binárias, recorrências e somas. As ordens individuais 1,1,3,3,3,3 reduziram-se a uma ordem comum 7. No horizonte 3000 a fusão integral levou 22,61 ms contra 15,40 ms em separado, incluindo síntese e verificação. A fusão apenas de iguais levou 16,18 ms. Custos em [alignment.txt](alignment.txt). É perda líquida, apesar da redução de ordem. Não há evidência de ganho amortizado sem medir reuso.
* [Síntese a partir da regra](orbit.py). As fórmulas para duas somas foram produzidas sem fornecer os invariantes. Testes exploratórios de validade e sensibilidade em [orbit.txt](orbit.txt). A anulação necessária pode falhar, assim como a existência de um relógio linear. Não usar esses exemplos posteriores como evidência independente.

## Reprodução e custos

Execute no diretório III com asserções habilitadas. Os dados públicos estão locais. Os scripts de aquisição são opcionais.

    python -B symbolic.py dev valid > /tmp/dev.csv
    python -B symbolic.py geo sum4 pell comb fraction prob escape > /tmp/symbols.csv
    python -B evaluate.py > /tmp/scores.csv
    python -B confirm.py > /tmp/confirm.csv 2>/tmp/confirm-errors.log
    python -B summarize.py
    python -B active.py
    python -B alignment.py
    python -B orbit.py

summarize.py lê os CSV arquivados. Tempos por perf_counter_ns, em microssegundos nos CSV. Pico incremental em bytes via tracemalloc em execução separada, sem RSS. Os testes simbólicos incluem construir e transformar a entrada, descobrir, compilar, checar, avançar e reconstruir. Incluem caches internos aquecidos entre repetições. O painel público cronometra formar prefixos, ajustar, comparar, verificar as restrições e gerar previsões. Exclui aquisição de dados, preparo dos lotes comuns, inicialização do interpretador, importações, comparação final com gabarito e gravação. As medições são de custo natural, sem teto físico de FLOPs. Execuções parcialmente concorrentes no mesmo computador e ordem fixa em alguns controles limitam inferências temporais. Não se reivindica significância estatística. O custo de construir os enunciados e adaptadores simbólicos manualmente permanece fora das medições.

[oeis.json](oeis.json) e [extra.json](extra.json) contêm excertos numéricos dos b-files da [OEIS Foundation Inc. e colaboradores](https://oeis.org/), com URL e índice inicial por série, sob [CC BY-SA 4.0](https://oeis.org/wiki/The_OEIS_End-User_License_Agreement). Foram recortados os primeiros 32 pares disponíveis, sem preencher termos. O log de busca bibliográfica contém consultas malsucedidas para permitir retomada.

**Próximo ciclo.** Investigar agrupamento por modos com um limite de risco calibrado antes de testar, comparar gate a retenção exclusivamente individual, testar relógios racionais em seções singulares e separar o custo de traduzir enunciados do custo de sintetizar operadores. Prioridade tecnológica atual para o HORIZON permanece em aberto. Não houve integração.
