# Ensaio futuro com parâmetros fixos

Não havia endpoint controlado de inferência configurado, chave de experimento disponível ou servidor local identificado. A sessão conversacional não oferece réplicas controladas com telemetria. Nenhuma inferência foi simulada. O utilitário offline prepara pedidos e pontua respostas reais após revisão.

    python -B protocol.py prepare /tmp/lote --seed 98372
    python -B protocol.py score /tmp/lote

O primeiro comando cria um diretório novo com requests.jsonl e private.json. Para um ensaio cego use outra semente privada e mantenha o gabarito, gerador e repositório fora do alcance do modelo. A segunda chamada exige results.jsonl produzido pelo executor do modelo e pelos revisores. O teste local de preparação gerou 432 pedidos, sem envio. A tarefa piloto é uma família de somas iteradas com gabarito por simulação direta. Como a estrutura é próxima do desenvolvimento, não constitui teste de generalização. Para isso congelar geradores adicionais por domínio antes da avaliação.

Fixar modelo, revisão, ferramentas base, temperatura, política de sementes, limites de contexto, custo por unidade, margem de equivalência, tamanho de amostra por poder estatístico em piloto separado e regra de interrupção. Repetir por semente em diretórios independentes. Executar na ordem aleatória dos pedidos, em contextos novos. Usar em todos o mesmo requisito de resposta inteira e prova. Entregar ao modelo somente a pergunta e os recursos do braço.

|Braço|Recursos autorizados no protocolo|
|---|---|
|A|Resposta direta sem ferramentas|
|B|Busca convencional, revisão e seleção por verificador|
|C|Redução de estado com certificado, sem salto temporal|
|D|Alinhamento entre propostas, com verificação de hipóteses comuns|
|E|Extração de observáveis ou projeção pela regra normalizada|
|F|Compilação do avanço temporal quando houver relação provada|
|G|Reconhecimento dos casos admissíveis e abstenção se o certificado falhar|
|H|Composição com custo do controlador e ablações registradas|
|I|Dez contextos separados, sementes distintas, sem troca de mensagens e mesmo seletor|

No regime equal, reservar o mesmo custo total por item para cada braço, inclusive a soma dos dez contextos em I. No natural, usar limites definidos previamente por configuração. Se faltar custo físico, explicitar a unidade substituta. Cobrar preparação do auxílio, chamadas, tokens de entrada, saída, preenchimento e deliberação disponível, memória, verificação e tempo externo. Separar custo frio e reutilização. Cada resposta será revista sem identificação do braço por dois avaliadores com desempate, exigindo validade geral do argumento e correção da instância. Registrar erro ou estouro como fracasso, sem substituir o item.

O arquivo de retorno usa um objeto JSON por pedido. Campos id idêntico ao pedido, answer inteiro ou null, proof_ok booleano adjudicado, cost numérico, calls e tokens totais, external_ms e strategies como número de classes matemáticas distintas verificadas. Anexar prova, registros por chamada, versão, sementes, custo discriminado, revisão e limite aplicado para auditoria. O script agrega contagem, acertos válidos, custo, chamadas, tokens, tempo externo, diversidade, taxa e custo por solução. Não executa inferência, adjudicação nem fiscalização do orçamento. Antes de comparar resultados auditar os limites, separar cobertura oracular de seleção real e construir intervalos pareados por família e item. Usar tentativas base independentes para definir itens difíceis, nunca a própria derrota em A no lote final.
