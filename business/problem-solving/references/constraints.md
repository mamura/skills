# Teoria das Restrições
O desempenho de um sistema é limitado por um pequeno número de pontos (as restrições), e melhorar qualquer outro ponto não aumenta o resultado final.

## Procedimento
1. Defina o sistema analisado, o seu objetivo e a medida de desempenho que importa (vazão, prazo de entrega, receita, entregas por período).
2. Mapeie o fluxo do sistema, da entrada ao resultado final, listando as etapas ou recursos envolvidos.
3. Identifique a restrição: o ponto que limita o desempenho do conjunto. Os sinais típicos são fila acumulada antes da etapa, recursos a jusante ociosos esperando por ela e etapa que opera sempre no limite da capacidade. Confirme com dados e indique o nível de evidência.
4. Explore a restrição: extraia o máximo dela sem investir. Elimine desperdício, paradas, retrabalho e trabalho que ela não deveria fazer, e garanta que ela nunca fique sem trabalho.
5. Subordine o resto à restrição: ajuste o ritmo das outras etapas ao dela, pois produzir além do que a restrição absorve só gera estoque e fila.
6. Se a restrição ainda limitar o resultado, eleve-a: invista para aumentar sua capacidade (recursos, automação, nova etapa em paralelo).
7. Quando a restrição deixar de limitar o sistema, verifique onde a nova restrição aparece e volte à etapa de identificação. Não deixe que regras e hábitos adaptados à restrição antiga permaneçam.
8. Defina como verificar o efeito: a medida de desempenho do sistema deve melhorar, e não apenas a de uma etapa.

Não otimize etapas que não são a restrição esperando melhorar o resultado do sistema. O ganho local não se converte em ganho global.

Não identifique a restrição por impressão. Verifique com dados (fila, tempo de espera, capacidade, utilização) e diga o que é fato e o que é suposição.

Não invista para elevar a restrição antes de explorá-la. Muitas vezes há capacidade perdida que se recupera sem custo.

Não trate a restrição como permanente. Ao ser resolvida, outra assume o papel, e a análise deve ser repetida.

Não use para problemas sem fluxo ou sem limite de capacidade. O método se aplica melhor a sistemas com etapas encadeadas, e as restrições podem também ser políticas, de mercado ou de regras, e não apenas de capacidade física.

## Resultado e verificação
Mostre o mapa do fluxo, a restrição identificada com a evidência, as ações de explorar, subordinar e elevar (quando necessário) e o ganho esperado na medida de desempenho do sistema. Indique as suposições e o que poderia indicar que a restrição está em outro lugar. Para a verificação, defina a métrica global, os indicadores da restrição (fila, utilização, tempo de espera), a data de reavaliação e como detectar a próxima restrição.