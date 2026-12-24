# II · Da descoberta de igualdades à síntese de hipóteses auxiliares

## 1. Modelo, alcance e diversidade

Uma estratégia descreve objetos livres gerados por constantes e construtores. Cada estratégia i fornece um estado em espaço vetorial racional e regras de avaliação. Para um mesmo objeto, as observações podem contar subestruturas, acumular uma grandeza aritmética ou calcular momentos. Exigimos uma tradução comprovada para a mesma álgebra de objetos. Não exigimos a mesma representação interna. Constantes entram por coordenada homogênea. Produtos de dois estados filhos são bilineares. Uma atualização polinomial admite esta técnica se encontrarmos um conjunto finito de monômios fechado pelas substituições. A iteração x↦x² já produz graus ilimitados como funções do valor inicial livre.

A representação conjunta é o vetor de observações, com operadores unários A e binários B. O compartilhamento efetivo é uma relação indutiva entre componentes. Um funcional g prova uma igualdade se gx(t)=0 para todo objeto t. Um espaço D de linhas é certificado se anula as constantes e W=ker D é fechado pelas regras. Indução estrutural prova a validade simultânea. Manter os decodificadores de cada componente preserva todas as observações nas quais se definiram as estratégias, sem assegurar a preservação de justificativas alternativas ou de criatividade futura.

**Completude relativa, conhecida.** O espaço R gerado linearmente pelos estados alcançáveis é fechado por linearidade e bilinearidade. Portanto R⊥ certifica todas as igualdades lineares verdadeiras. Construir R por expansão de vetores independentes termina com no máximo d dimensões. No caso unário, para metas G a soma dos espaços gerados por gA_w é o menor D indutivo contendo G, pois cada preimagem de uma igualdade necessária é necessária. Uma linha com valor inicial não nulo fornece contraexemplo. Descartar uma linha dependente preserva todas as continuações por linearidade. Em busca por largura, se a primeira violação tivesse sido descartada antes, alguma continuação de um gerador anterior também violaria, com comprimento não maior. Isso justifica counter em proof.py.

**Compactação.** Escolha coordenadas livres de W e uma inclusão J de posto pleno. Com inversa à esquerda P, a dinâmica reduzida é PAJ e PB(J·,J·). A reconstrução J é exata porque a imagem é invariante. Eliminações sucessivas compõem inclusões e projeções. No mínimo alcançável, aplicar a redução de alcançabilidade de novo é ponto fixo até mudança de base. Para tarefas que observam só algumas saídas, identificar x,y se todo contexto de uma lacuna dá a mesma saída em ambos. A diferença está no anulador do espaço de observações transportadas por contextos com irmãos alcançáveis. A substituição de dois filhos pode ser decomposta em duas substituições de um filho. Logo a equivalência é congruência em objetos alcançáveis. O quociente preserva toda observação contextual e identifica o máximo possível sob esse critério. Esta é minimização semântica de autômatos. Dimensão pequena pode produzir operadores densos mais caros.

## 2. Lemas forçados por contextos parciais

Sejam K estados já exibidos por testemunhas, G as metas, e D₀=span G. Itere acrescentando, para g na base corrente, todas as linhas

    gA,   gB(a,·),   gB(·,a)       para a em K.

Denote o limite por D_K. O custo adicional de novos exemplos pode ser restrito a uma base da expansão de span K. Não é necessário avaliar todos os pares de objetos.

**Teorema da dimensão auxiliar.** Para qualquer certificado linear contendo G, D_K está contido nele. Se alguma linha derivada não anula uma constante, a meta correspondente é falsa, recuperável registrando os contextos. Caso contrário, forme J para ker D_K e teste para cada g e B se a matriz da forma gB restringida por J é zero, isto é, JᵀM_gJ=0. Se todos passam, o número mínimo de lemas lineares independentes além de G é exatamente dim D_K−dim D₀. O espaço mínimo é único. Isso vale mesmo que K não gere R. Se span K=R e as metas são verdadeiras, o teste pode ainda falhar em estados inalcançáveis.

**Prova.** Em qualquer certificado os exemplos pertencem ao núcleo. Fixar um irmão em um exemplo transforma o construtor em aplicação linear que preserva o núcleo. Logo a linha transportada pertence ao anulador do núcleo, o próprio espaço certificado. Indução dá a inclusão. Fechamento unário já foi imposto. As matrizes restritas nulas equivalem a fechamento binário por avaliação em uma base de cada argumento. Atinge-se assim a cota inferior. Para a última afirmação considere constante zero em três dimensões, meta z=0 e B(u,v)=(0,0,u₁v₂). R é zero, mas o teste falha. Acrescentar x=0 ou y=0 resolve, sem menor certificado por inclusão. Pode-se adicionar uma coordenada constante um independente, com produto dos uns, sem mudar a obstrução. □

**Quanto ainda falta se o teste falha?** Em W de dimensão m, uma forma residual de posto r que zere em U×U, U de codimensão c em W, satisfaz r≤2c. Numa base adaptada, as primeiras m−c linhas têm suporte apenas nas últimas c colunas e o restante tem no máximo c linhas. Assim são necessários pelo menos ⌈r/2⌉ lemas adicionais. Vale também para qualquer combinação de formas residuais, incluindo as formas de construtores distintos. Se a forma é simétrica real com inércia (p,q,z), a cota sobe a max(p,q), pois U não encontra nenhum dos subespaços definidos positivo e negativo fora do zero. Sobre os racionais não se infere realização da cota. A forma x²−2y² não admite reta isotrópica racional. Uma violação sobre vetores livres não é um contraexemplo matemático até a reconstrução de objetos.

**Consequência para transferência.** Se o teste passa separadamente para metas i, a soma dos espaços mínimos certifica a união, pois a interseção dos núcleos permanece fechada. Para dois grupos, a economia em dimensões de prova é dim(D₁∩D₂). O tempo de descobrir essa interseção pode exceder a economia. Se só a união passa, a fórmula de minimalidade pode ser aplicada diretamente à união. Em geral a verificação de um único lema pode exigir outro que só foi proposto por uma estratégia diferente.

## 3. Exemplos que distinguem transferência, redundância e interferência

Árvores binárias plenas. L conta folhas, I nós internos, E soma profundidades de folhas, H soma profundidades internas, P conta pares não ordenados de folhas e Q calcula L² por recorrência. A folha dá L=Q=1 e as demais grandezas zero. No nó, L soma, I soma mais um, E soma mais L esquerdo e direito, H soma mais I esquerdo e direito, P soma mais L₁L₂ e Q soma mais 2L₁L₂. A interpolação descobriu

    a=L−I−1,   e=E−H−2I,   q=Q−2P−I−1.

As substituições dão a'=a₁+a₂, e'=e₁+e₂+a₁+a₂, q'=q₁+q₂ nos estados normalizados. Fixar a folha em e e subtrair e produz a. Assim a é forçado como direção auxiliar mesmo sem solicitar contagem de folhas. O espaço de e sozinho falha. O espaço de q sozinho passa. A hipótese inicial de que q também precisaria de a foi refutada em bridge.py e confirmada pela expansão. O cancelamento dos termos de dois filhos torna q autônomo. Isto distingue dependência semântica de mera ocorrência das mesmas variáveis.

Daí E=H+2I≥2I por não negatividade e L²=L+2P. Alterar a regra de E somando L₁−L₂ preserva todos os testes diagonais de composição em filhos iguais. Um nó com uma cereja e uma folha refuta a nova identidade. Em termos de operadores, a diagonal perde a parte antissimétrica. O verificador completo detecta o defeito. O exemplo evidencia por que um contexto precisa variar independentemente do outro.

## 4. Intuição como síntese de uma tradução executável

Separe alvos y e observações disponíveis z. Busque y=Cz. Para palavras, particione A em blocos Ayy,Ayz,Azy,Azz. A condição exata para invariância do gráfico inteiro é

    Ayy C + Ayz = C(Azy C + Azz)

para cada letra, mais compatibilidade inicial. Para árvores, substitua (Cz,z) nos dois filhos e iguale coeficientes bilineares. Isso é suficiente para todos os objetos e necessário para invariância de todo o gráfico. Se os z alcançáveis não geram o domínio, a identidade pode ser verdadeira sem passar neste teste. Faltam relações internas nos próprios z.

**Critério antecipado.** Para qualquer lote de exemplos, se um alvo não está no espaço das colunas observadas do dicionário, nenhuma continuação de treinamento resolve a tradução linear nesse dicionário. Se há consistência e posto r em m colunas, cada alvo ainda admite m−r graus de liberdade. Se um candidato passa na verificação global, interrompa mesmo com r<m. Se r=m, falha de invariância com exemplos alcançáveis refuta a existência da tradução universal. De fato, se ela existisse, os exemplos gerariam o gráfico e o fecho por bilinearidade seria obrigatório. Em posto parcial, um contraexemplo concreto à tradução corrente aumenta o posto do dicionário ou prova inconsistência, pois o valor previsto em combinações antigas é fixo. No máximo m−r aumentos. Uma falha de invariância abstrata isolada não autoriza esse argumento.

**Uso direto.** Se I,H já foram produzidos por outra estratégia, calcular E=H+2I dispensa a árvore. Sem esses dados ainda se paga a leitura da entrada. O ganho mais forte demonstrado é decidir a identidade para uma família infinita por pequenos casos mais prova estrutural. A técnica não demonstra busca geral de representações.

## 5. Aritmética, combinatória e desigualdades

Para palavra de dígitos em base b, N é o valor posicional, F=Σ_{j≥1}⌊N/b^j⌋. Acrescentar a dá N'=bN+a, F'=F+N por deslocamento. Para b primo, F é a valoração de N! nesse primo por contagem de múltiplos de cada potência. C_i conta dígitos i e P_ij pares de posições ordenadas por posição com rótulos i,j. Uma terceira representação mantém S=Σw_a, T=S², U=Σw_a², Q_ij=C_iC_j. As regras de proof.py vêm de expandir quadrados e incrementar contagens. Os coeficientes abaixo são ajustados a partir de estados alcançáveis e verificados por indução, sem fornecer a fórmula final ao ajuste.

    N=(b−1)F+Σ i C_i
    S=Σ w_i C_i, U=Σ w_i² C_i
    T=U+2Σ w_i w_j P_ij
    Q_ij=P_ij+P_ji+[i=j] C_i.

T tem incremento 2w_a S+w_a², logo a prova por pares precisa da ponte S=Σw_i C_i quando algum peso é não nulo. Da não negatividade dos pares resulta T≥U para pesos não negativos. Com pesos −1,1 a palavra 01 viola a extensão sem sinal. Para w_i=i, combinar as representações elimina S e T e fornece

    (N−(b−1)F)² ≥ Σ i² C_i,

com igualdade exatamente quando há no máximo um dígito não nulo. A folga é 2Σij P_ij, onde ij denota o produto i vezes j. Nenhuma relação só entre N,F e S distingue a distribuição das parcelas na demonstração por pares. A recombinação produz o certificado de sinal. Os passos de não negatividade e interpretação aritmética foram feitos analiticamente. Os programas sintetizam as igualdades lineares. São identidades elementares conhecidas ou consequências imediatas.

**Atalho sem percorrer os dígitos, com condições.** Se o pedido é F e o sumário de contagens já existe, a primeira tradução substitui todas as divisões por potências por um produto escalar e divisão exata. Para b=2 compare também com popcount nativo. Sem sumário, construir C pode custar tanto quanto o problema. Uma caixa preta arbitrária de transição não oferece garantia análoga. Numa cadeia com estados novos e universo suficientemente grande, um adversário pode responder cada consulta de sucessor na ponta com estado ainda intocado. Antes de n consultas duas extensões diferentes dão pontas de passo n distintas. Isso exclui salto universal exato nesse modelo.

## 6. Custo e classificação

Com d coordenadas, posto r de alcançabilidade, s símbolos e eliminação densa incremental, gerar e reduzir sr vetores unários custa O(sr d²) operações de corpo. Para forma binária densa com d saídas, r² pares custam O(r²d³) por construtor por contração direta. Restringir k formas residuais após sua formação custa O(kd³) por multiplicação usual, além do custo de formar as combinações, que pode chegar a O(kd³). Em tensor esparso o custo real segue os suportes das substituições. Reajustar após cada crescimento pode custar O(d⁴) só em eliminações. O protótipo mantém ainda uma fila de sucessores. Estes limites não incluem o comprimento dos inteiros. Provas e tempos são para aritmética exata, com risco de crescimento de coeficientes.

Alcançabilidade, congruências, interpolação, indução e síntese por contraexemplos têm antecedentes claros. A combinação da cota por contextos parciais, teste tensorial, inércia e diagnóstico de dimensão auxiliar é a proposta teórica deste ciclo. As provas são próprias, mas a prioridade é indeterminada.
