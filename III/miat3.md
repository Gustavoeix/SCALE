# MIAT 0.3 · Competência, descoberta e custo de acesso

Considere mundos ω, distribuição μ, instâncias observáveis e um conjunto S(ω) de certificados válidos. Fixe M, interface de ações, auxiliares H, custos incluindo a produção dos auxiliares e um orçamento por execução B. A fronteira F_H(B) é o supremo de Pr[saída em S(ω)] entre programas uniformes admissíveis com custo ≤B. A medida é relativa ao domínio e ao verificador. A classe ampliada deve poder desligar H gratuitamente para que a fronteira seja monotônica em H. Em hardware com inicialização inevitável isso é uma hipótese, não uma identidade.

## Generalização para informação interativa não linear

Num domínio finito, uma política determinística de aquisição π induz células C de transcrições completas, mesmo com consultas adaptativas não lineares. Com decodificação final livre, o sucesso ótimo é

    Σ_C max_s μ(C ∩ {ω : s em S(ω)}).

A prova escolhe um certificado por folha. Misturar políticas não supera o melhor valor no mesmo teto de custo. Com tempo de síntese limitado, a expressão é limite superior. É exata se uma política uniforme admissível implementa as escolhas ótimas no orçamento restante. A condição informacional para acerto certo é interseção não vazia dos conjuntos de certificados em cada célula de massa positiva, desconsiderando mundos nulos. Para tarefas de resposta única isso se reduz a constância na célula. Para provas, conhecer a verdade do enunciado pode deixar a interseção de testemunhas vazia.

**Separação.** Há m certificados e um único válido, uniforme. O verificador responde se uma proposta está correta. Reconhecer um candidato custa uma chamada. Com b verificações adaptativas e uma saída final sem custo, descobrir o certificado tem probabilidade ótima min(1,(b+1)/m). No ramo de todas as rejeições há no máximo b escolhas prévias e uma final. Enumerar propostas distintas atinge a cota. Uma estatística pré-existente que reduz a célula a k candidatos uniformes troca m por k. Se foi calculada pelas mesmas consultas, seu preço já entra em b. Isso distingue descoberta, reconhecimento e acesso computacional.

**Alinhamento e diversidade.** Duas interfaces com a mesma partição podem ter custos de decodificação diferentes. A diversidade útil condicionada ao histórico é o ganho de massa certificável sob o refinamento da partição. Em tarefas de resposta única uniforme entre m mundos distinguíveis, t leituras com no máximo q respostas cada dão no máximo q^t/m de sucesso, limitado a um. Isso dá limite inferior para alinhar entre m correspondências que exigem respostas distintas. Se uma permutação de estratégias preserva todas as observações e troca as respostas, nenhuma computação interna quebra essa simetria. Em saída explícita ainda se paga por todos os símbolos reconstruídos.

## Amplificação e composição

Para um conjunto A de mecanismos, defina interação entre X,Y como F_{A+X+Y}−F_{A+X}−F_{A+Y}+F_A no mesmo orçamento. Sinal positivo caracteriza complementaridade, zero aditividade e negativo sobreposição de ganhos ou competição. Interferência destrutiva de uma política concreta é perda de sucesso ou aumento de custo a competência constante, mesmo que a fronteira permita desligá-la.

* O exemplo de duas recorrências de ordem dois em descoberta.md tem uma versão de prova sob custo limitado. A permite somente a transcrição de cada canal isolado. X permite cotejar os dois, Y autoriza resolver a relação comum e emitir um certificado de unicidade. Com saída exigindo ambas as próximas respostas, sem chutes e sob essas restrições, só o par completa a prova. Se o solucionador inicial já executa essas operações, esse exemplo de ganho de classe desaparece.
* Para interação puramente informacional, sejam m≥2, i,j uniformes independentes entre 0 e m−1 e meta i+j. Sem dados a moda tem probabilidade 1/m, com qualquer coordenada continua 1/m, com ambas vale um. Interação 1−1/m mesmo com decisão ótima. Duas interfaces que revelam a mesma soma dão interação negativa. Isso não depende de bits lineares.
* Em trajetórias com operador comum, o custo ótimo em leituras para descoberta integral é o déficit de posto do teorema 3. Alterar o orçamento de r−1 para r, r o déficit, permite prova universal completa naquele mundo pela política ativa. Abaixo do limiar nenhuma política correta em todo o domínio pode parar ali. Essa transição refere-se à identificação exata da continuação. Uma resposta isolada pode estar acessível antes.

**Ciclos de amplificação.** Se as descobertas são extensões estritas de um espaço de evidência dentro de dimensão d, existem no máximo d−r₀ etapas que aumentam o posto. Se uma mudança de representação promove novas dimensões, use uma função de potencial comum, por exemplo o número de pares de mundos ainda indistinguíveis num domínio finito fixo. Cada refinamento estrito exclui ao menos um par, de modo que não há ciclo produtivo ilimitado nessas condições. Reformulações bijetivas podem reduzir o custo de decodificar sem reduzir esse potencial. Creditar separadamente a economia verificada evita contar cada reescrita como nova descoberta. Para reutilização só há crescimento de capacidade dentro de B se o auxílio libera recursos líquidos suficientes para uma nova ação produtiva.

## Princípio variacional e orçamento

Quando o modelo de ordem d está certificado, cada leitura ambígua reduz o déficit em exatamente um. Para consultas com preços diferentes, a ordem pode importar. Se existe um menu fixo de linhas conhecidas consultáveis independentemente, o problema é minimizar Σ c_j x_j sujeito a as linhas escolhidas completarem o espaço desejado módulo W. Com preços não negativos, ordenar por preço e acrescentar apenas linhas independentes é ótimo. Prova por troca de bases, substituindo em uma solução ótima a próxima linha que fecha o circuito com a escolha gulosa e preservando o posto. Isso é o matroide linear clássico. O argumento não vale quando uma consulta cara libera depois uma família barata. Em dois eixos, uma ação de custo 3 que fornece o primeiro eixo e libera o segundo por 0 supera comprar o segundo por 2 antes de ainda precisar da ação de 3.

Para uma representação candidata R, use o custo líquido estimado

    J(R)=preparo + alinhamento + prova + reconstrução + custo residual de consultas + perdas por erro e abstenção.

Se o espaço futuro é desconhecido, a deficiência de posto é limitada superiormente por d−posto(A) e inferiormente pelo posto das janelas terminais módulo W. Uma transformação cujo limite inferior exceda o melhor custo viável pode ser descartada. Para agrupar operadores, a condição de grau do mdc em descoberta.md filtra fusões que pioram o termo quadrático. Para o avanço de horizonte n use o menor entre custo de iteração estimado e descoberta mais custo de quadratura. Em regime conjectural a recompensa de uma previsão com probabilidade p, ganho 1 e perda λ é p−λ(1−p). Para λ=1, previsão exige p>1/2 antes de cobrar a busca. O teste de confirmação mostra que concordância parcial pode reduzir erros, sem garantir calibração universal.

## Equivalência multiagente

Condicione no item. Para N indicadores de acerto com média marginal p e correlação comum ρ, escreva Z para o número de acertos. Se 0<p<1,

    Np / [1+(N−1)(p+ρ(1−p))] ≤ Pr(Z>0) ≤ min(1,Np).

A desigualdade inferior segue de (E Z)²≤E Z² Pr(Z>0) e expansão do segundo momento. A superior é a união. Independência dá 1−(1−p)^N. Averiguar por item antes de integrar. Considere uma única instância assistida cuja informação acessível produz células C. Se o limite de sucesso por células ficar abaixo da cobertura de N, não pode haver equivalência com seleção perfeita. Quando o canal único consegue reproduzir a distribuição das respostas relevantes e o seletor do grupo dentro do custo, equivalência é suficiente por simulação. Correlações aos pares não identificam a cobertura para N≥3. Três bits independentes e três bits uniformes sujeitos a paridade par têm as mesmas marginais e correlações, porém cobertura 7/8 e 3/4. Recombinar descobertas parciais pode ultrapassar a cobertura de respostas completas, caso em que se deve comparar os dois lados com o mesmo direito de recombinação.

**Desfechos.** Eficiência é custo menor no mesmo nível de validade. Maior probabilidade é aumento vertical de F. Expansão da classe resolvida exige mudar a possibilidade de sucesso certificado em uma família sob o teto. Descoberta exige produzir o certificado sem recebê-lo. Transferência exige repetir o ganho em outra distribuição congelada. Este ciclo demonstra expansões relativas em modelos abstratos e mede algoritmos simbólicos. Nenhuma dessas comparações estabelece equivalência ao Astra.
