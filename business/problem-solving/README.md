# Skills para Codex / Claude

## [problem-solving](business/problem-solving/SKILL.md)

Uma skill que recebe um problema descrito em linguagem natural, identifica a metodologia mais adequada entre 22 opções e a aplica para produzir uma análise fundamentada, uma recomendação e próximos passos executáveis.

Funciona no Claude (claude.ai e Claude Code) e segue o padrão aberto Agent Skills, então o mesmo SKILL.md pode ser usado em outras ferramentas compatíveis. A pasta inclui também agents/openai.yml para uso no ChatGPT.

### O que a skill faz

1. Identifica o problema, o objetivo e as restrições.
2. Escolhe o método mais simples que responda à questão central (ou o método que você pedir).
3. Aplica o método seguindo o guia correspondente.
4. Entrega a recomendação, as limitações da análise, as informações que poderiam mudar a conclusão e os próximos passos.
 
Ela diferencia fatos, hipóteses e estimativas, não inventa dados e faz perguntas apenas quando falta uma informação decisiva.

### Metodologias incluídas
 
| Necessidade | Métodos |
| --- | --- |
| Estruturar o problema | MECE |
| Investigar causas | 5 Porquês, Ishikawa, Teoria das Restrições |
| Priorizar | Pareto, Eisenhower, RICE, MoSCoW |
| Escolher entre alternativas | Matriz de decisão ponderada, Custo-benefício, Árvore de decisão |
| Analisar o contexto estratégico | SWOT (FOFA), Cinco Forças de Porter, Planejamento de cenários |
| Antecipar riscos e agir sob mudança | Pré-mortem, Matriz de risco, Ciclo OODA |
| Melhorar processos | Ciclo PDCA |
| Gerar ideias | Primeiros Princípios, Pensamento lateral, SCAMPER |
| Planejar a execução | 5W2H |
 
Cada método tem um guia em `problem-solving/references/`, carregado apenas quando é escolhido.

### Instalação

#### Claude.ai

1. Baixe o ZIP da skill na página de [Releases](../../releases). O ZIP deve ter a pasta `problem-solving/` na raiz.
2. Abra [claude.ai/plugins](https://claude.ai/plugins).
3. Use **Add** e escolha **Upload plugin** (que também aceita ZIPs de skills).
4. Confirme que a skill está ativada em "Your plugins".
 
Em planos Team e Enterprise, um administrador pode precisar liberar skills ou o upload.

#### ChatGPT

Para usar em todos os projetos, execute uma vez em uma pasta onde queira manter o clone. O link simbólico acompanha as atualizações do repositório.

```bash
git clone https://github.com/mamura/skills.git mamura-skills
mkdir -p "$HOME/.agents/skills"
ln -s "$PWD/mamura-skills/business/problem-solving" "$HOME/.agents/skills/problem-solving"
```

Se já tiver o clone, entre na raiz dele e use `$PWD/business/problem-solving` como origem do link. Para uso em um único projeto, coloque a pasta inteira em `.agents/skills/problem-solving/` na raiz do projeto.

### Como usar

A skill é acionada quando você descreve um problema complexo ou pede ajuda para decidir, priorizar, investigar causas ou avaliar riscos. Você também pode pedir um método pelo nome.
 
Exemplos de pedidos:
 
- "Meu site está lento. Por onde eu começo a investigar?"
- "Tenho 30 tarefas e uma semana. Como priorizar?"
- "Devo aceitar a oferta A ou a B? Use uma matriz de decisão."
- "Vou lançar um produto em dois meses. O que pode dar errado?"
- "Use $problem-solving para analisar minha decisão e sugerir como testar a recomendação."
 
```text
$problem-solving Tenho duas semanas para lançar o MVP.
O mapa funciona, mas ainda faltam busca, filtros e favoritos.
Como definir o que entra na primeira entrega?
```

```text
$problem-solving Use Ishikawa para investigar por que o tempo
de resposta da busca dobra nos horários de pico.
```

Perguntas factuais simples, traduções e problemas com solução direta não precisam da skill, e ela os responde diretamente.

No primeiro caso, espere uma proposta de escopo que considere o objetivo mínimo do lançamento. No segundo, espere hipóteses e verificações para distinguir as causas.

Veja os [cenários de avaliação](tests/problem-solving.md) para experimentar a seleção automática e conferir os cálculos.
