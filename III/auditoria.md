# Auditoria e fontes · terceira rodada

Partida conferida pelo hash completo 41bcf618bca6a74f779df05fbaddf80230722f66 e integridade Git. Revisão sequencial pela mesma instância, incluindo os registros de resultados negativos e as tabelas dos dois ciclos. checks.py, II/validate.py e II/bridge.py passaram novamente. Isso não é revisão por pares nem uma nova medição de todos os tempos anteriores.

|Resultado|Auditoria e limite de prioridade|
|---|---|
|C1|A igualdade da média força a fórmula de borda, mas não a suficiência para qualquer utilidade. Dobradiças com salto de inclinação unitário são essenciais. Para dois limiares fixos os três intervalos já dão perda zero. Reformulação de aproximação da quadrática por tangentes.|
|C2|O argumento uniforme usa positividade estrita para controlar a razão entre máximo e mínimo em cada célula. A densidade proporcional a √f coincide com equalizar curvatura vezes comprimento ao quadrado. Derivação específica em ordem convexa, prioridade aberta.|
|C3|O limite inferior exige uma tarefa que exponha a dimensão toda. Uma família só de afins dá perda zero. A troca sucessiva de uma coordenada na regra do ponto médio requer a medida uniforme auxiliar, não independência da lei original. A condição de densidade inferior é dispensável como observado em II. Expoente conhecido, cota para a classe de envelopes sem prioridade confirmada.|
|S1 e S2|O piso conjunto exige que as secantes adicionadas sejam admissíveis e os empates não revelem mais informação. A contagem por nível reusa inclinações. A ordem de convergência é antecedida pelo algoritmo de aproximação por envoltórias. O resultado de risco conjunto depende do modelo de oráculo.|
|II · dimensão auxiliar|A minimalidade é entre certificados lineares no mesmo espaço. Se K contém um estado inventado, a prova falha. Para a cota de posto, a forma deve anular o produto de dois núcleos, não apenas sua diagonal. Uma forma alternada não nula refuta a versão diagonal. Extensão de fechos contextuais e álgebra linear, prioridade aberta.|
|II · informação e orçamento|O argumento por translação depende da uniformidade condicional. Uma distribuição degenerada admite acerto sem leitura. O teste de custo marginal exige persistência dos candidatos. Reformulações de argumentos clássicos.|
|III · proposições 1 e 2|Casos de Krylov, Koopman, aniquiladores e recorrências. O programa não procura todo conjugador possível. Tempo sublinear em n só em operações de corpo com posto limitado.|
|III · teorema 3|A base matemática do argumento é a constância de uma forma num espaço afim. A formulação de custo de continuação por fronteiras e sua economia por interseção são extensões candidatas, sem prioridade verificada. As medições públicas não satisfazem a promessa em geral.|
|III · projeção|Derivação por Newton da estrutura de uma ação aditiva com seção. Não equivale a descobrir todos os invariantes de um mapa arbitrário. A projeção racional não distingue órbitas inteiras.|
|III · MIAT|Limites por folhas, segundo momento, troca de bases e composição são aplicações de resultados conhecidos. O ganho universal da fusão e a confiabilidade de uma continuação única aprendida de dados curtos foram refutados.|

## Leitura e busca

[Consulta Crossref](literature.md) e [segunda busca](auditsearch.md) preservam respostas por título, ruído e falhas. Foram examinados trechos dos seguintes trabalhos primários.

* [Brunton et al., Koopman invariant subspaces](https://arxiv.org/abs/1510.03007). Uma evolução linear finita exige o fecho apropriado dos observáveis. Aqui se pede apenas a saída escolhida, com identidade polinomial global. A equação do estado completo não precisa linearizar.
* [Bostan e Mori, A Simple and Fast Algorithm for Computing the N-th Term of a Linearly Recurrent Sequence](https://arxiv.org/abs/2008.08822). Métodos rápidos para avançar recorrências já existem. A implementação didática usa redução quadrática e não concorre com o melhor algoritmo assintótico.
* [CLUE, redução exata por agregação](https://arxiv.org/abs/2004.11961). Antecedente de redução com observáveis obrigatórios para equações diferenciais. A pergunta de tempo discreto tratada aqui produz observáveis polinomiais não necessariamente lineares no estado.

Antecedentes por metadados, sem cotejo integral. [Rote, convergência do algoritmo sandwich](https://doi.org/10.1007/BF02238642), [aproximação convexa de 1975](https://doi.org/10.1016/0022-247X%2875%2990095-5), [minimização de autômatos em árvores](https://doi.org/10.23638/LMCS-13%281%3A16%292017), [invariantes polinomiais de laços](https://doi.org/10.1145/1005285.1005324), [aprendizagem espectral](https://doi.org/10.1007/s10994-013-5416-x). A comparação com a literatura de realização parcial simultânea e quantização por ordem convexa segue incompleta. A busca de prioridade não sustenta declaração de ineditismo.

## Model 7

Reconsulta do [relatório primário, §5.1.2](https://www.anthropic.com/dec-2026-alignment-risk-update), índice público da Anthropic e [Golden Library](https://www.anthropic.com/research/tools-for-a-golden-library). O texto extraído do relatório confirma a definição por ausência de raciocínio verbalizado e o horizonte de 14 mil tokens equivalentes com incerteza significativa. A seção admite exemplos no prompt, reescrita, repetição e preenchimento. Não localizei o enunciado da conjectura, execução individual, controle de exposição ou prova curta relatados. Mantém-se a distinção entre a evidência agregada e o episódio não verificado em [II](../II/auditoria.md). A síntese direta de III é uma analogia funcional verificável em álgebra, sem conclusão sobre a causa do comportamento do modelo.
