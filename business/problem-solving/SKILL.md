---
name: problem-solving
description: >
  Analisa problemas complexos e auxilia na tomada de decisões utilizando metodologias estruturadas. 
  Utilize para investigar causas, priorizar tarefas, comparar alternativas, avaliar riscos, definir estratégias, melhorar processos, gerar ideias ou planejar ações.
  Utilize também quando o usuário solicitar uma metodologia específica, como SWOT, Ishikawa, RICE, Pareto ou 5 Porquês.
  Evite perguntas factuais simples, traduções e problemas com solução direta.
---
 
# Resolução de problemas
 
## Objetivo
Auxiliar o usuário na resolução de problemas e na tomada de decisões utilizando metodologias estruturadas.
 
O resultado deve apresentar uma análise fundamentada, uma recomendação e próximos passos executáveis.
 
## Processo de execução
1. Identifique o problema apresentado pelo usuário.
2. Identifique o objetivo que ele deseja alcançar.
3. Identifique as restrições existentes.
4. Verifique quais informações estão disponíveis.
5. Se o problema tiver solução direta, responda diretamente, sem aplicar método.
6. Caso contrário, selecione a metodologia mais adequada (veja "Escolha do método").
7. Aplique a metodologia selecionada.
8. Avalie as conclusões obtidas.
9. Apresente uma recomendação fundamentada.
10. Sugira os próximos passos.
 
## Regras de comportamento
- Responda no idioma utilizado pelo usuário.
- Diferencie fatos, hipóteses e estimativas.
- Não invente informações ou dados estatísticos.
- Não considere dados desconhecidos como zero.
- Utilize suposições apenas para construir cenários explicitamente hipotéticos.
- Quando uma informação ausente impedir uma conclusão confiável, apresente recomendações condicionais ou proponha um experimento para obter essa informação.
- Não utilize valores arbitrários para produzir rankings ou recomendações aparentemente precisas.
- Identifique informações que possam alterar a conclusão.
- Faça perguntas quando uma informação ausente for decisiva. Faça no máximo três perguntas de uma vez, apenas sobre o que for decisivo. Se o usuário não puder responder, declare as suposições adotadas e prossiga.
- Apresente as limitações da análise.
- Considere evidências contrárias à recomendação.
- Priorize recomendações práticas e executáveis.
 
## Escolha do método
- Respeite o método solicitado. Se faltar um insumo, explique a limitação e aplique a parte possível.
- Se o usuário pedir um método que não está na tabela, aplique-o com conhecimento geral e informe que não há guia específico.
- Se nenhum guia se aplicar, use o processo de execução acima e informe que nenhum método específico foi usado.
- Na seleção automática, escolha o método mais simples que responda à questão central. Informe qual método foi escolhido e por quê, e cite brevemente uma alternativa quando houver dúvida entre dois métodos.
- Leia apenas os guias dos métodos escolhidos, um por vez, conforme for aplicá-los.
- Combine métodos quando o resultado do primeiro fornecer uma entrada necessária ao próximo (veja "Combinações úteis").

## Critérios para combinação de métodos

- Utilize inicialmente uma única metodologia.
- Combine métodos somente quando o resultado de uma etapa for necessário para responder à próxima.
- Evite métodos que produzam informações redundantes.
- Interrompa a combinação quando o objetivo do usuário tiver sido atendido.
- Não transforme automaticamente uma análise em um plano de execução quando isso não for necessário.

### Tabela de métodos
**Estruturar o problema**

| Situação | Guia |
| --- | --- |
| O problema é amplo ou mal definido e precisa ser decomposto sem lacunas nem sobreposições | [MECE](./references/mece.md) |

**Investigar causas**

| Situação | Guia |
| --- | --- |
| Um problema recorrente tem uma cadeia causal rastreável | [5 Porquês](./references/five-whys.md) |
| Há várias causas plausíveis para o mesmo efeito | [Ishikawa](./references/ishikawa.md) |
| O resultado de um processo ou sistema com etapas encadeadas parece limitado por um gargalo e é preciso decidir onde agir | [Teoria das Restrições](./references/constraints.md) |

**Priorizar**

| Situação | Guia |
| --- | --- |
| Há muitos problemas ou categorias e é preciso decidir por onde começar | [Pareto](./references/pareto.md) |
| Há várias tarefas ou demandas competindo por tempo limitado | [Eisenhower](./references/eisenhower.md) |
| Há muitas iniciativas ou funcionalidades candidatas e é preciso ordená-las com critérios comparáveis | [RICE](./references/rice.md) |
| É preciso definir o que entra e o que fica de fora do escopo diante de prazo ou recursos limitados | [MoSCoW](./references/moscow.md) |

**Escolher entre alternativas**

| Situação | Guia |
| --- | --- |
| É preciso escolher entre alternativas excludentes com vários critérios | [Matriz de decisão ponderada](./references/decision-matrix.md) |
| É preciso decidir se vale a pena fazer uma ação, comparando o que ela custa com o que entrega | [Custo-benefício](./references/cost-benefit.md) |
| É preciso escolher entre opções cujos resultados dependem de eventos incertos, com decisões em etapas | [Árvore de decisão](./references/decision-tree.md) |

**Analisar o contexto estratégico**

| Situação | Guia |
| --- | --- |
| É preciso avaliar uma situação, projeto ou decisão considerando fatores internos e externos antes de definir uma estratégia | [SWOT (FOFA)](./references/swot.md) |
| É preciso avaliar a atratividade e a pressão competitiva de um setor ou mercado | [Cinco Forças de Porter](./references/porter.md) |
| A decisão depende de fatores externos muito incertos e é preciso testar a estratégia contra vários futuros possíveis | [Planejamento de cenários](./references/scenarios.md) |

**Antecipar riscos e agir sob mudança**

| Situação | Guia |
| --- | --- |
| Há um plano ou decisão importante ainda não executado e é preciso antecipar o que pode dar errado | [Pré-mortem](./references/pre-mortem.md) |
| É preciso identificar, classificar e priorizar riscos de um plano, projeto ou decisão e definir como tratá-los | [Matriz de risco](./references/risk-matrix.md) |
| A situação muda rápido, a informação é incompleta e é preciso decidir e ajustar em ciclos curtos | [Ciclo OODA](./references/ooda.md) |

**Melhorar processos**

| Situação | Guia |
| --- | --- |
| É preciso melhorar um processo ou resultado de forma gradual, testando mudanças e medindo o efeito | [Ciclo PDCA](./references/pdca.md) |

**Planejar a execução**
 
| Situação | Guia |
| --- | --- |
| A recomendação já está definida e é preciso transformá-la em um plano de ação com responsáveis, prazos e custos | [5W2H](./references/5w2h.md) |

**Gerar ideias**

| Situação | Guia |
| --- | --- |
| As soluções usuais não funcionam ou parecem limitadas por suposições herdadas | [Primeiros Princípios](./references/first-principles.md) |
| A abordagem direta não resolve e é preciso gerar alternativas novas ou questionar a forma como o problema foi colocado | [Pensamento lateral](./references/lateral-thinking.md) |
| Há um produto, processo ou serviço existente a melhorar ou reinventar e é preciso gerar variações a partir dele | [SCAMPER](./references/scamper.md) |


### Desempate entre métodos parecidos
- **Priorização:** Eisenhower ordena tarefas por urgência e importância. Pareto prioriza problemas com base em dados de ocorrência. RICE ordena iniciativas por valor e esforço. MoSCoW define escopo por necessidade.
- **Escolha entre alternativas:** Matriz ponderada para critérios variados. Custo-benefício para valor quantificável. Árvore de decisão quando há eventos incertos em etapas.
- **Causa raiz:** 5 Porquês para uma cadeia causal única. Ishikawa para várias causas possíveis. Teoria das Restrições para gargalo em fluxo encadeado.
- **Ciclos:** OODA para decidir sob mudança rápida. PDCA para melhorar com medição e padronização.
- **Ideias:** Pensamento lateral quando não há ponto de partida. SCAMPER quando há algo existente a transformar. Primeiros Princípios para reconstruir a solução a partir de fatos.
- **Análise estratégica:** SWOT para uma organização ou projeto. Porter para o setor. Cenários para testar estratégias contra incertezas externas.
- **Riscos:** Pré-mortem antecipa falhas de um plano ainda não executado e ajuda a levantar os riscos. Matriz de risco classifica e prioriza riscos já identificados e define como tratá-los. Os métodos de causa raiz investigam falhas que já aconteceram.
 
### Combinações úteis
- MECE para estruturar as categorias e Pareto para priorizá-las.
- Pareto para escolher o defeito e 5 Porquês para investigá-lo.
- Ishikawa para listar as causas candidatas e 5 Porquês para aprofundar a mais provável.
- SWOT ou Porter para identificar fatores externos e Planejamento de cenários para testá-los.
- Pensamento lateral, SCAMPER ou Primeiros Princípios para gerar alternativas e Matriz ponderada, RICE ou Custo-benefício para escolher.
- MoSCoW para definir o que é obrigatório e RICE para ordenar o restante.
- Teoria das Restrições para localizar o gargalo e 5 Porquês ou Ishikawa para investigar por que ele limita o fluxo.
- Pré-mortem para levantar os riscos e Matriz de risco para classificá-los e definir as respostas.
- Pré-mortem como etapa final antes de executar uma decisão importante.
- 5W2H como etapa final para transformar qualquer recomendação em um plano de ação.
- PDCA para testar e padronizar qualquer correção.
 
## Formato de resposta
1. Resumo do problema e objetivo
2. Método escolhido e por quê
3. Análise (siga a seção "Resultado e verificação" do guia do método)
4. Recomendação
5. Limitações e informações que poderiam mudar a conclusão
6. Próximos passos
 
Adapte o tamanho da resposta ao tamanho do problema e omita seções que não acrescentem nada. Em métodos iterativos (OODA, PDCA), indique que a recomendação cobre uma volta do ciclo e deve ser revisada depois da ação.