![Problem Solving • 22 métodos para tomar decisões com IA](./cover.webp)

# Problem Solving

[![Licença MIT](https://img.shields.io/badge/Licen%C3%A7a-MIT-3054AB)](../../LICENSE) [![22 métodos](https://img.shields.io/badge/M%C3%A9todos-22-CBEF30)](#métodos) [![Instalação no Codex e no Claude](https://img.shields.io/badge/Instala%C3%A7%C3%A3o-Codex_%2B_Claude-132447)](#instalação)

[Baixar problem-solving.zip](https://github.com/mamura/skills/raw/refs/heads/master/dist/problem-solving.zip) · [Ler o SKILL.md](./SKILL.md) · [Ver os testes](../../tests/problem-solving.md)

Você pode começar com uma pergunta como “Onde estamos perdendo tempo?” ou pedir um método específico, como SWOT. A skill orienta o assistente a identificar o objetivo, separar fatos de hipóteses e propor uma forma de verificar a conclusão. Se faltar um dado decisivo, ele pode fazer até três perguntas por vez.

## Instalação

Use o ZIP acima. O botão **Code → Download ZIP** do GitHub baixa o repositório inteiro, com uma estrutura diferente da esperada para importar uma skill.

### Claude na web

1. Abra [Plugins](https://claude.ai/plugins) e escolha **Add → Upload plugin**. Se a sua conta mostrar **Customize**, abra **Skills → + → Create skill → Upload a skill**.
2. Envie `problem-solving.zip` sem descompactar e confira se a skill está ativa. Em contas de equipe, a disponibilidade depende das permissões da organização.
3. Em uma nova conversa, escreva “Use a skill problem-solving” e cole o exemplo abaixo.

### Codex e Claude Code

Descompacte o ZIP. Copie a pasta `problem-solving` inteira para o diretório da ferramenta. Escolha apenas um escopo por ferramenta para evitar cópias duplicadas.

| Ferramenta | Todos os projetos | Na raiz de um projeto | Como chamar |
| --- | --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/` | `.agents/skills/` | `$problem-solving` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `.claude/skills/` | `/problem-solving` |

Confira se o arquivo ficou em `skills/problem-solving/SKILL.md`, sem uma segunda pasta com o mesmo nome. Abra uma nova sessão e use o comando da tabela antes do pedido. A instalação local é independente da instalação na web.

### Alternativa para quem usa Git no Linux ou WSL

Se preferir acompanhar as mudanças pelo Git, use um link simbólico no lugar da cópia. Execute em uma pasta onde queira guardar o repositório. Se já tiver um clone, entre na raiz dele e pule os dois primeiros comandos.

```bash
git clone https://github.com/mamura/skills.git mamura-skills
cd mamura-skills
destino="$HOME/.agents/skills"  # Para Claude Code, use "$HOME/.claude/skills"
mkdir -p "$destino"
ln -sT "$PWD/business/problem-solving" "$destino/problem-solving"
```

Se o destino já existir, confira a instalação anterior antes de continuar. Para atualizar o link com a nova versão da skill, execute `git pull --ff-only` na raiz do clone. Quem instalou pelo ZIP precisa baixar a nova cópia.

## Primeiro teste

Copie este pedido na conversa depois de chamar a skill.

```text
Recebemos 1.000 pedidos por dia. Cada pedido passa pelas quatro etapas.
Conseguimos separar 1.200, conferir 850, embalar 1.100 e expedir 1.300 por dia.
A diretoria quer contratar mais gente para separar os pedidos.
Isso resolveria os atrasos? Como verificar?
```

### Como conferir a resposta

A Teoria das Restrições ajuda a identificar a etapa que limita o fluxo. Se as capacidades informadas se mantiverem, a conferência limita a saída a 850 pedidos. O saldo diário é de 150 pedidos pendentes. Ampliar apenas a separação não aumenta a capacidade da conferência.

Uma forma de testar a hipótese é contar entradas, saídas e filas por etapa durante um turno. Se a conferência ficar ociosa por falta de pedidos, investigue o que impede a chegada do trabalho antes de investir em capacidade.

## Outros exemplos

- **Restaurante**  
  “A receita subiu de R$ 80 mil para R$ 120 mil, mas o lucro caiu de R$ 15 mil para R$ 8 mil. Começamos a vender por delivery. Que dados ajudariam a explicar a queda?” Confira se o assistente investiga os custos antes de culpar o delivery.
- **Produto**  
  “Tenho uma semana para lançar um mapa de lojas. Use MoSCoW para avaliar busca, vitrine, favoritos e tema escuro.” Observe se a resposta considera o objetivo mínimo do lançamento.
- **Software**  
  “A busca fica lenta entre 9h e 11h. Use Ishikawa para separar possíveis causas e sugerir medições.” Procure testes que ajudem a distinguir as hipóteses.

## Métodos

| Necessidade | Métodos |
| --- | --- |
| Estruturar o problema | [MECE](./references/mece.md) |
| Investigar causas | [5 Porquês](./references/five-whys.md), [Ishikawa](./references/ishikawa.md), [Teoria das Restrições](./references/constraints.md) |
| Priorizar | [Pareto](./references/pareto.md), [Eisenhower](./references/eisenhower.md), [RICE](./references/rice.md), [MoSCoW](./references/moscow.md) |
| Escolher entre alternativas | [Matriz de decisão ponderada](./references/decision-matrix.md), [Custo-benefício](./references/cost-benefit.md), [Árvore de decisão](./references/decision-tree.md) |
| Analisar o contexto estratégico | [SWOT (FOFA)](./references/swot.md), [Cinco Forças de Porter](./references/porter.md), [Planejamento de cenários](./references/scenarios.md) |
| Antecipar riscos e agir sob mudança | [Pré-mortem](./references/pre-mortem.md), [Matriz de risco](./references/risk-matrix.md), [Ciclo OODA](./references/ooda.md) |
| Melhorar processos | [Ciclo PDCA](./references/pdca.md) |
| Gerar ideias | [Primeiros Princípios](./references/first-principles.md), [Pensamento lateral](./references/lateral-thinking.md), [SCAMPER](./references/scamper.md) |
| Planejar a execução | [5W2H](./references/5w2h.md) |

As [instruções](./SKILL.md) orientam o assistente a consultar apenas os guias selecionados. Ele pode combinar métodos quando uma etapa depende do resultado de outra. Por exemplo, Pareto identifica o defeito mais frequente e os 5 Porquês ajudam a investigar sua origem.

Encontrou um resultado inesperado? [Relate o caso](https://github.com/mamura/skills/issues/new) com um exemplo anonimizado, a ferramenta e a resposta esperada.
