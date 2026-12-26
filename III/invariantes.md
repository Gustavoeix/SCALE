# Invariantes a partir da regra, sem especificar a meta

Investigação exploratória posterior aos painéis. A pergunta em orbit.py é extrair a estrutura preservada pela própria evolução polinomial F sobre Qᵐ. A entrada contém somente as expressões de F e as variáveis do estado. Não é preciso indicar uma função objetivo, grau de um possível primeiro integral, direção de translação ou família de monômios. Há uma hipótese estrutural forte que o método tenta certificar.

## Projeção por diferenças finitas

Sejam Kf=f∘F, Δ=K−I e X a função identidade vetorial. Forme X, ΔX, Δ²X e assim por diante até encontrar Δ^{d+1}X=0. Resolva por coeficientes polinomiais a equação para uma forma linear u com u(F(x))−u(x)=1. Se faltar uma condição, abstenha-se. Defina

    B(t,x) = Σ_{j=0}^d binom(t,j) Δ^j X(x)
    P(x) = B(−u(x),x).

**Teorema.** As coordenadas de P geram toda a álgebra de invariantes polinomiais de F. O par (u,P) é uma mudança de coordenadas polinomial com inversa (t,p)↦B(t,p) sobre Q × {u=0}. Nessa representação F incrementa só t. P é idempotente. Para qualquer outra estratégia com sua própria regra satisfazendo as hipóteses, o mesmo operador de translação resolve o avanço no respectivo tempo. Identificar pontos entre duas seções diferentes exige uma correspondência adicional.

**Prova.** Para n natural, Newton dá B(n,x)=(I+Δ)^nX(x)=Fⁿ(x). Logo B(t,B(s,x))=B(t+s,x) e u(B(t,x))=u(x)+t por identidade polinomial, pois as igualdades valem na grade infinita dos naturais em cada variável de tempo. Segue u(P)=0, P(B(t,x))=P(x), P(p)=p quando u(p)=0 e B(u(x),P(x))=x. Se h é invariante polinomial, h(B(n,x))=h(x) para todo n, portanto também em t=−u(x). Assim h=h∘P. Toda função polinomial das coordenadas de P é invariante pela mesma identidade. Eliminar uma coordenada com coeficiente não nulo em u deixa m−1 coordenadas livres, algebricamente independentes por restrição à seção. □

**Limite da equivalência.** P identifica órbitas da ação aditiva racional interpolada. Para a ação discreta, dois pontos com P igual estão na mesma órbita bilateral exatamente quando seus tempos diferem por um inteiro. Por exemplo 0 e 1/2 para F(x)=x+1 têm P igual mas não são conectados por iteração inteira. Para evolução apenas futura exigir ainda diferença não negativa. Não usar a projeção isolada para decidir alcançabilidade discreta.

**Estabilidade e escolha.** Uma conjugação afim invertível preserva anulação das diferenças de ordem positiva e existência de u, pois uma constante aditiva no relógio pode ser descartada. A seção pode mudar. A transição entre duas seções é a restrição da nova projeção à antiga seção e sua inversa é a restrição oposta, pela lei de grupo. Uma conjugação polinomial não linear pode ocultar o relógio linear. Se Δ^d x_i≠0 e d≥1, existe ainda o relógio racional Δ^{d−1}x_i/Δ^d x_i no aberto onde o denominador não zera, pois o denominador é invariante. A prova vale nessa região para a ação em pontos e para invariantes polinomiais por restrição. O protótipo não implementa esse recurso e não o contabiliza como acerto.

## Experimento e contraprovas

Para F=(x+1,y+x²,z+y) a construção encontrou d=4 e u=x. Além da coordenada nula produziu automaticamente

    y − x³/3 + x²/2 − x/6
    z − xy + x⁴/4 − x³/6 − x²/4 + x/6.

O primeiro resolve a soma de quadrados, o segundo o acúmulo de somas parciais. O fecho linear mínimo de y no exemplo bidimensional de descoberta.md não continha o primeiro integral. A substituição do tempo por um polinômio do estado cria uma direção ausente naquele fecho. Esse é o mecanismo de complementaridade entre compilação, reconhecimento e descoberta. A expressão geral B(n,x) permite responder a novos horizontes sem percorrer n estados.

O programa verificou cada integral por substituição e a inversa por expansão, inclusive após duas misturas lineares invertíveis. Medianas de três execuções 10,20, 43,68 e 41,22 ms, incluindo síntese e verificação mas excluindo geração das instâncias. Registros em orbit.txt. O caso (x+y,y,z) atinge diferenças nulas mas não tem relógio linear global, pois tem pontos fixos. O caso (x+1,2y,z) tem relógio, porém Δʲy=y para j≥1. Ambos causam abstenção. O limite de busca é sete diferenças úteis. Abstenção não prova ausência de invariantes.

A construção custa d+1 substituições vetoriais, uma eliminação linear sobre os monômios da primeira diferença, expansão da projeção e verificação. O tamanho dos resultados intermediários pode dominar o custo. Para uma única consulta pequena, a iteração direta frequentemente vence. A hipótese sobre diferenças garante que o último estágio é uma **prova**, sem depender de validar pontos genéricos.

**Antecedentes.** Interpolação de Newton, ações aditivas e o teorema da seção para derivações localmente nilpotentes são conhecidos. Ver G. Freudenburg, *Algebraic Theory of Locally Nilpotent Derivations*, 2ª ed., Springer, 2017, e a literatura sobre *nice polynomial maps* e inversão por diferenças. A demonstração acima usa a evolução discreta fornecida como entrada. Não reivindicamos novidade do teorema da seção ou da fórmula de Newton. A aplicação ao diagnóstico do que a representação mínima de uma pergunta deixa invisível é uma proposta do SCALE.
