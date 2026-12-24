# Revisão estruturada e catálogo | rodada 1

Pergunta de inclusão — o trabalho oferece mecanismo ou controle que distingue menor trabalho, maior cobertura, preservação de valor e simples paralelismo? [OpenAlex](busca.md) registra oito expressões, cinco primeiros resultados por relevância cada, inclusive ruído. [Script](busca.py) permite repetir a consulta, cuja classificação pode mudar. Triagem por título, exclusão de coincidências lexicais sem mecanismo pertinente. Dois achados de compressão entraram no corpus dirigido de 18 registros [arXiv](fontes.md), demais 16 por seleção temática. Ali constam títulos, autores, URLs e resumos originais extraídos com [fontes.py](fontes.py). Os identificadores abaixo remetem a esse arquivo. Consultas adicionais de trechos dos PDFs de 2408.03314, 2410.08146, 2412.06769 e 2004.03082. Demais resultados são relatos dos autores em resumos. Sem replicação dos artigos, busca exaustiva, dupla triagem ou meta-análise. Registros OpenAlex isolados são pistas, não evidência de resultados.

|ID|Fundamento e evidência relatada|Custo, limitação e teste para SCALE|
|---|---|---|
|2408.03314|Snell et al. distribuem inferência por dificuldade, com ganhos em faixas solucionáveis|Cobrar estimativa de dificuldade, revisões e verificador. A combinação de busca em árvore PRM com revisões ficou aberta no estudo. Comparar fronteiras por faixa|
|2305.20050|OpenAI compara supervisão de etapas e de resultados em MATH, libera PRM800K|Rótulos e avaliação por etapa custam. Medir transferência a provas com ordem alternativa|
|2410.08146|PAV estima mudança de probabilidade sob política auxiliar, relata ganhos de eficiência|Rollouts custam e a escolha da política auxiliar permanece aberta. Testar inversões de ranking|
|2203.11171|Votação de trajetórias amostradas melhora GSM8K e outras tarefas|Custo cresce com amostras. Maioria pode errar em bloco. Comparar cobertura com seleção verificável|
|2305.10601|Busca e avaliação de estados, 74% contra 4% no Game of 24 reportado|Ramificação e julgamentos. Unificar estados por multiconjunto de números quando regras permitirem|
|2004.03082|egg adia restauração de congruência até fronteiras de fase, com estudos de caso|Saturação cresce com regras. Limitar por obrigações relevantes e cobrar extração|
|1106.1819|Darwiche e Marquis classificam linguagens por concisão, consultas e transformações tratáveis|Compilação pode dominar. Medir ponto de equilíbrio por família de consultas|
|2006.08381|DreamCoder induz bibliotecas hierárquicas por síntese e aprendizagem bayesiana|Busca e treinamento prévios. Congelar biblioteca antes de testar estruturas novas|
|2412.06769|Meta e colaboradores exploram estados contínuos em planejamento lógico|Requer ativações e passos recorrentes. Comparar com compartilhamento simbólico sob custo completo|
|2312.04511|LLMCompiler organiza dependências e chamadas paralelas, relata redução de latência|Escalonamento e ferramentas. Controlar trabalho agregado com execução serial do mesmo DAG|
|2307.13702|Anthropic intervém na cadeia e encontra fidelidade variável|Várias inferências e intervenções fora de distribuição. Contrastar perturbações semanticamente neutras|
|2305.04388|Vieses no prompt podem mudar respostas sem aparecer na explicação|Testes pareados exigem chamadas extras. Randomizar ordem e rótulos|
|2206.14858|Minerva transfere pré-treino quantitativo a problemas científicos|Treino adicional e amostragem. Separar aquisição paramétrica de assistência externa|
|2207.00747|Ensembles de justificativas melhoram tarefas avaliadas|Geração múltipla e dependência entre respostas. Medir cobertura incremental por família|
|1706.03762|Atenção permite paralelismo no treino de tradução|Atenção densa quadrática no comprimento para dimensão fixa. Contabilizar prefill e cache|
|1603.08983|ACT aprende parada em redes recorrentes e segmentação emergente|Treinamento e passos internos. Testar parada externa com sinais observáveis|
|2511.14258|Controle de entropia relata comprimento de 20% em seis benchmarks|Muda pesos. Verificar custo de exploração e treino amortizado|
|2605.08776|Destilação mista com KL relata até 27,1% menos tokens em Qwen3-1.7B|Professor, aluno e treino. Comparar compilação externa sem alterar parâmetros|

## Referenciais matemáticos e lacunas

Referências clássicas para conferência, fora da amostra de resumos. Blackwell (1953), *Equivalent Comparisons of Experiments*, e Le Cam (1964), *Sufficiency and Approximate Sufficiency*, motivam comparação por decisões e simulação. Tishby, Pereira e Bialek, [The Information Bottleneck Method](https://arxiv.org/abs/physics/0004057), trocam informação de entrada por relevância preditiva. Gray e Neuhoff (1998), *Quantization*, distinguem modelos de distorção. O custo de decodificar a estatística não decorre de informação mútua. A busca encontrou [Quantization and martingale couplings](https://doi.org/10.30757/alea.v19-01), a cotejar em detalhe com C2.

Selinger et al. (1979), *Access Path Selection in a Relational Database Management System*, e [Pipelining in multi-query optimization](https://doi.org/10.1145/375551.375561) motivam comparar planos de custo compartilhado. Rissanen (1978), *Modeling by shortest data description*, motiva cobrar biblioteca e reutilização. Levin e Nave (2007), *Tensor Renormalization Group Approach to Two-Dimensional Classical Lattice Models*, motivam controlar dimensão de fronteira. A heurística Dalmatian e TxGraffiti em busca.md são concorrentes para filtrar conjecturas. Falta comparar diretamente a dominância por exemplos com ganho certificado em obrigações.

Próxima busca de prioridade deve incluir aproximação adaptativa de funções convexas por oráculo de primeira ordem, desigualdades de Jensen compostas, aproximação de curvas ROC, discretização de distribuições de crenças e otimização biobjetivo por soma ponderada. Os limites deste repositório são derivações independentes, possivelmente redescobertas.
