# SCALE · Checkpoint II

**Conclusão.** Um lema necessário em outra representação pode ser deduzido aplicando um contexto à própria meta. Quando o espaço encontrado passa em um teste bilinear, temos uma prova de que nenhuma demonstração por invariantes lineares no mesmo estado usa menos direções auxiliares independentes. O teste também distingue dependências aparentes que desaparecem por cancelamento. A conclusão é relativa ao sistema de prova escolhido.

Em árvores binárias plenas, a meta sobre profundidade de folhas e profundidade interna força a relação entre número de folhas e número de nós internos. Uma meta sobre pares de folhas, aparentemente dependente da mesma relação, admite indução sem ela. A combinação dos testes e das provas está em [Fundamentos e demonstrações](teoria.md). O [estudo de acessibilidade e orçamento](miat2.md) mostra como usar um contexto para excluir famílias de variáveis antes de interpolar uma resposta. A [auditoria](auditoria.md) inclui os resultados anteriores, a revisão de prioridade e a fonte primária do Model 7.

## O que mudou desde 94bb55c

O checkpoint I partilhava caminhos ótimos para custos afins e verificava uma família decisória por limiares. Neste ciclo, as estratégias comparam recorrências, observações aritméticas, contagens combinatórias e produtos de quantidades. As metas são igualdades universais em objetos de tamanho ilimitado. Os operadores são obtidos por ajuste exato e checados por indução, sem tabela de respostas. A descoberta é restrita a traduções entre observações fornecidas. O método ainda precisa que alguém formule os observáveis e traduza as regras de cada domínio. Não há comparação quantitativa direta com tempos de caminhos mínimos porque o problema mudou.

## E3 · Traduções em palavras

[proof.py](proof.py) e [data.csv](data.csv). Para cada base, três condições de pesos, natural e duas geradas com sementes 83 e 99. Cinco medições em ordem embaralhada por condição. Mediana entre as três medianas em milissegundos. Os tamanhos de alfabeto são regimes diferentes, não repetições iid.

|Base|Fecho anterior completo|Provas separadas|Fecho conjunto|Teste direto do gráfico|Tentar a cada posto|
|---|---:|---:|---:|---:|---:|
|2|0,347|0,400|0,391|0,308|1,183|
|4|3,932|1,969|1,971|1,788|13,506|
|7|23,467|8,130|7,999|7,465|121,504|

O controle forward calcula todo o espaço alcançável, ajusta as identidades e reconfere o fechamento. Separate e joint usam os mesmos exemplos e o mesmo ajuste, depois provam cada linha ou o grupo por transporte posterior. A diferença isola o efeito de compartilhar a prova. Rank testa diretamente a invariância do gráfico, sem construir o fecho posterior. Early tenta o fecho conjunto após cada nova dimensão de amostra. Em base 7, 58 exemplos independentes foram necessários nesse ajuste. As provas separadas somaram 33 dimensões e a conjunta 32. O ganho de tempo conjunto frente às separadas foi cerca de 1,6% na mediana, pequeno demais para alegar vantagem robusta. O ganho sobre forward é sensível à implementação e ao custo de reconferir o espaço. Nenhum desses métodos vence necessariamente uma fórmula conhecida escrita à mão.

O teste counter modifica cada meta acrescentando uma ocorrência de um par de dígitos iguais ao maior dígito. As 159 alterações nas nove condições foram detectadas com testemunha mínima de comprimento dois. [validate.py](validate.py) compara valores com definições diretas em todas as palavras até comprimento quatro nas bases 2,3,5,8 e constrói o contraexemplo de pesos com sinal. As verificações adicionais são controles de correção separados do cronômetro de síntese.

## E4 · Indução em árvores e dependência de representação

[trees.py](trees.py) e [trees.csv](trees.csv). Incluímos h contagens de folhas por profundidade exata como alternativas no dicionário. Pairs verifica todos os pares de vetores livres do gráfico proposto. Tensor contrai as formas esparsas após substituição. Adaptive usa a mesma contração tentando encerrar antes da saturação. As duas primeiras estratégias expandem estados até a dimensão do dicionário. Medianas de sete execuções, ms.

|h|Pares|Tensor|Adaptativo|Combinações até ajuste completo / adaptativo|
|---|---:|---:|---:|---:|
|3|0,606|0,314|0,176|26 / 4|
|8|2,579|1,557|0,180|101 / 4|
|16|11,151|7,900|0,253|325 / 4|
|32|65,677|40,563|0,244|1157 / 4|

Quatro combinações são quatro avaliações da regra entre estados, além da folha, dos ajustes e dos testes universais. A ordem inicial favorece as variáveis úteis. Ela foi deliberadamente desafiada. [bridge.py](bridge.py) confere a dimensão mínima em quatro conjuntos de metas para cada h. A mutação antissimétrica em trees.py passa no teste diagonal selecionado e é detectada na verificação completa.

**Falha de robustez.** [order.py](order.py) e [order.csv](order.csv) permutam o dicionário em seis sementes e usam aritmética racional normalizada. Com h=32, o adaptativo variou de 5 a 1090 combinações. Na semente 1 gastou 83,83 ms ante 61,10 ms do tensor. Priorizar autodependência (persist) recuperou 4 combinações nas 18 condições. É ajuste exploratório nos mesmos dados. O controle tensor já evita a expansão redundante da checagem por pares.

**Transferência negativa.** Em [holdout.csv](holdout.csv), novas sementes 101–106 e perfis exponenciais de profundidade substituem os histogramas, mantendo as metas. Para h=12, persist gastou 10,26 ms contra 7,29 ms do tensor, mediana das seis medianas de três execuções. Todos os perfis passaram a depender de si mesmos. Em h=4 e 8 também perdeu. Esta é uma mudança de representação, não uma família de teoremas inteiramente nova.

**Nova hipótese após a falha.** [holdout.py](holdout.py) inclui agora slope. [followup.csv](followup.csv) preserva a segunda execução. A ordenação pela diagonal do operador que acrescenta uma folha reduziu a busca para quatro combinações nas seis permutações com h=12. Nesse lote, a mediana foi 0,801 ms contra 7,077 ms do tensor e 8,667 ms de persist. O alinhamento de índices ao comparar expressões foi corrigido após uma asserção revelar que os vetores estavam em bases permutadas distintas. As respostas são comparadas após desfazer a permutação. O mecanismo foi escolhido usando a falha anterior. É preciso teste independente contra mudanças de base densas e problemas com espectros coincidentes. Um reconhecimento específico por quem conhece a solução pode ignorar diretamente todas as colunas extras.

## Reprodução, custos e limites

No diretório II, com Python 3.12 padrão, sem desativar asserções, execute

    python -B ../checks.py
    python -B proof.py > /tmp/proof.csv
    python -B validate.py
    python -B trees.py > /tmp/trees.csv
    python -B bridge.py
    python -B order.py > /tmp/order.csv
    python -B holdout.py > /tmp/holdout.csv

O script atual de holdout reproduz as quatro condições de followup. O CSV inicial antecede a quarta condição e a reconversão de índices. Os scripts de bibliografia são opcionais e dependem da rede. [Ambiente](env.txt). Medidas por perf_counter_ns passam pela construção das matrizes, preparação específica, exploração, ajuste, seleção, substituição, checagem e retorno de coeficientes. Pesos de entrada, inicialização do Python, importações globais, validação cruzada, formatação e escrita ficam fora. Há importação local de Fraction, já aquecida no ensaio de palavras. Os CSV usam microssegundos. Peak é o pico de bytes alocados via tracemalloc em ensaio separado, sem memória residente do processo. A permutação em order.csv não mediu memória e sua conversão final de índices ocorre fora do tempo. O novo followup inclui essa conversão. Os métodos não recebem tempo fixo, medem custo natural para a mesma exigência de prova. Contagens de combinações permitem comparar limites de expansão, mas não igualam FLOPs. Não houve treinamento, chamadas ou tokens de LLM nos benchmarks. A elaboração humana das representações não é automática e não integra o tempo de solução. As execuções de árvores têm ordem fixa, amostras pequenas e instâncias correlacionadas. Não inferir significância ou eficiência geral.

## Protocolo A–G e retomada

Sem endpoint experimental controlado do Astra, as comparações de LLM permanecem pendentes. Uma sessão de pesquisa não permite executar dez réplicas independentes com telemetria. Usar o [protocolo de avaliação anterior](../miat.md) com os braços abaixo substituindo A–E.

|Braço|Intervenção congelada|
|---|---|
|A|Mesmo modelo, resposta direta|
|B|Revisão, votação e busca convencional com verificador comum|
|C|Redução de estado e eliminação de variáveis certificada|
|D|Transporte de metas entre estratégias e síntese de lemas forçados|
|E|Propor tradução parcial, testar indução e parar quando válida|
|F|C+D+E com ablações de cada componente e cobrança da seleção|
|G|Dez contextos e sementes separados, sem troca, mesmo seletor e teto por grupo|

Medir em orçamento natural e tetos comuns, com tempo de ferramentas, prefill, tokens de preenchimento, deliberação disponível, verificação e custo de gerar as representações. Comparar também a um solucionador simbólico sem LLM. Se as regras forem entregues prontas, separar esse estrato do teste a partir do enunciado natural. Repetir com conjecturas ocultas produzidas após o congelamento, com alterações que invalidem identidades plausíveis e com revisão cega. Reportar taxa de provas verificadas, testemunhas falsas, custo por acerto e distribuição de falhas conjuntas por família. Nenhum dado deste ciclo serve como teste independente dessa comparação.

**Questões abertas.** Primeiro, sintetizar os próprios observáveis a partir de enunciados e cobrar erros de tradução. Segundo, testar se novos contextos podem ser escolhidos para maximizar a redução de núcleos por custo sob mudanças de base desconhecidas. Terceiro, obter limites para o custo de prova quando há vários subespaços isotrópicos incompatíveis. Quarto, identificar a fonte do caso individual do Model 7. Quinto, executar A–G com acesso controlado. Não há recomendação de integração ao HORIZON neste estágio.

Investigação por uma instância com revisões adversariais sequenciais. Sem seis agentes independentes, sem Lean e sem alteração do HORIZON.
