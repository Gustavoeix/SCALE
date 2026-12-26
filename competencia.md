# 3.4 | O que a compressão preserva

Fixe prior e tarefas com utilidade limitada, incluindo uma tarefa constante. V é a utilidade esperada ótima. D_T(X,Z)=sup_τ[V_τ(X)−V_τ(Z)] é não negativa e subaditiva ao longo de cadeias por telescopagem. Para garbling, cada diferença é não negativa por simulação. Em experiências finitas Blackwell compara todos os problemas de decisão, com priors variáveis ou prior de suporte pleno e reponderação apropriada. A deficiência dirigida de Le Cam procura um único canal que simule X a partir de Z minimizando o pior erro em variação total por parâmetro. Para utilidades em [0,1] o simulador limita D por esse erro. A recíproca para T restrita e prior fixo não segue. Suficiência por recuperação do posterior preserva todas as decisões bayesianas sem restrição computacional.

## C1 | Verificação independente e condicional

Y binário, P=P(Y=1|X) uniforme em [0,1]. Z é qualquer canal de X com até K saídas, independente de Y dado X. Q=E[P|Z]. Para cada t em [0,1] escolha entre zero e Y−t. Pode-se somar t às duas ações para obter pagamentos em [0,1]. O envelope é (p−t)₊ antes da translação. Sem especificação adicional da família original, esta é uma reconstrução suficiente.

A perda g(t)=E[(P−t)₊−(Q−t)₊] é não negativa por Jensen. Se Q tem k≤K átomos distintos q_i em ordem, então g(t)=t²/2 até q_1 e (1−t)²/2 a partir de q_k, por igualdade das médias. Entre átomos g''=1. Num vão de comprimento h a média dos valores extremos excede o valor no meio por h²/8. Logo se sup g=δ os vãos internos medem no máximo √(8δ) e os de borda no máximo √(2δ). Somando, 1≤k√(8δ). Na partição uniforme em K células Q é o centro de cada uma. Só a célula [a,b] contendo t contribui, com perda min((t−a)²,(b−t)²)/2. Portanto

    inf_Z sup_t g(t) = 1/(8K²).

Isso cobre canais aleatórios. Igualdade força os centros equidistantes e g nula nas fronteiras entre células. Igualdade de Jensen para cada dobradiça nessas fronteiras exclui mistura de massa dos dois lados em uma mesma saída. Assim o quantizador ótimo é único salvo rótulos e conjuntos nulos.

**Auditoria.** Com um limiar conhecido bastam dois símbolos. Com utilidade multiplicada por dois a constante dobra. Se o limiar for sorteado uniformemente e o critério for média, integrar a dobradiça dá E[(P−Q)²]/2 e o ótimo é 1/(24K²), pois a célula de comprimento h contribui h³/24, a regra de centro mais próximo produz intervalos e Jensen iguala comprimentos. Nem toda tarefa binária admite a mesma normalização de inclinações. Não há confirmação de prioridade bibliográfica. O problema equivale à aproximação inferior da função stop-loss por uma distribuição discreta em ordem convexa. Pesquisar também quantização de canais binários e aproximação poligonal convexa antes de alegar novidade.

## C2 | Densidade variável e conexão com S2

Para densidade contínua f estritamente positiva em [0,1],

    lim K² D*_K = (∫√f)²/8.

Prova. Faça células de igual integral de √f e represente pela média condicional. A perda cresce até a média e decresce depois. Nesse ponto as integrais dos desvios à esquerda e à direita coincidem. Usando o lado mais curto a perda é ≤ max_célula f · h²/8. Como o menor f é positivo, a malha tende a zero e max/min tende uniformemente a um. Para a cota inversa tome canais a o(K⁻²) do ótimo. A prova de C1 com g''=f em cada vão dá h√min f ≤√(8δ) e metade desse limite nas bordas. A malha tende a zero, logo somar as integrais de √f nesses vãos dá no máximo (1+o(1))K√(8δ). □

A conexão é exata. A função de valor convexa das dobradiças tem tangente em a dada pela contribuição linear da cauda P>a. O máximo das tangentes nas fronteiras das células é a função stop-loss de Q, pois tangentes vizinhas se cruzam na média da célula. Assim selecionar limiares para preservar competência equivale aqui a selecionar consultas de suporte. Em S2 a curvatura pode concentrar-se adversarialmente. Em C2 a densidade é conhecida.

## C3 | Dimensão e regularidade

Seja P em [0,1]^d com densidade entre m>0 e M finito. Interprete as coordenadas como médias condicionais de d indicadores. Para tarefas cujos envelopes convexos são L-Lipschitz e incluem c‖p‖² com c>0 compatível, a taxa minimax é Θ(K^(−2/d)) a d fixo. A quadrática é realizável pelo supremo sobre a no cubo de c(2a·p−‖a‖²), com translação e escala se necessário.

**Inferior.** A perda quadrática é c E‖P−Q‖². K bolas de raio r=(2KMv_d)^(−1/d), v_d volume unitário, cobrem probabilidade no máximo 1/2. Resta perda ≥cr²/2.

**Superior, inclusive envelopes com quinas.** Divida cada eixo em n=⌊K^(1/d)⌋ partes. Em cada cubo subtraia um plano de suporte no centro geométrico. O resíduo não negativo integrado com densidade f é no máximo M vezes sua integral uniforme. A perda com média condicional subtrai ainda um resíduo não negativo. Somando, basta limitar o erro uniforme da regra dos pontos médios. Substitua uma coordenada por vez pelo centro da célula e use independência uniforme. Em uma fatia convexa unidimensional, o erro integrado em cada intervalo de largura h é ≤ h²/8 vezes a variação interna da derivada, pela representação como afim mais integral de dobradiças contra a segunda derivada distribucional e C1. A variação somada é ≤2L. Logo a perda é ≤ MdL/(4n²). □

**Falhas da universalidade.** Suporte finito permite erro zero. Se só uma projeção uniforme importa, C1 independe da dimensão ambiente. Para todas as funções 1-Lipschitz sem convexidade no critério de discrepância de expectativas, a distância ao conjunto dos centros dá Ω(K^(−1/d)) pelo mesmo argumento das bolas, e a grade dá O(K^(−1/d)). Este último é outro critério, não um envelope bayesiano comum. Gargalos de informação limitam I(X;Z)≤log K, mas símbolos raros e decodificação cara separam cardinalidade, taxa média e custo operacional.

## C4 | Restrição computacional

Use V_τ(X,b) com classe explícita de algoritmos, acesso e orçamento. Para T finita e ótimos atingidos, preservar com tolerância ε e orçamento b' equivale a existir para cada τ um decisor em Z de custo ≤b' com valor ≥V_τ(X,b)−ε. Isso permite decisores diferentes. Um simulador universal com erro η e custo s dá garantia suficiente b'=b+s e ε=η para utilidades unitárias, cobrando também a codificação. Exemplo de separação em árvore de consultas. X contém n bits justos independentes e sua paridade, Z só os bits. Há recuperação exata sem limite. Com menos de n leituras a paridade segue justa em toda folha de Z, contra acerto um em X com uma leitura. A deficiência para essa tarefa é 1/2. Invertendo a representação, materializar a paridade só compensa após cobrar sua construção.
