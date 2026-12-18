# Skills para Codex

## [problem-solving](business/problem-solving/SKILL.md)

Descreva uma decisão ou um problema em linguagem natural. A skill escolhe entre 20 métodos e consulta o guia adequado. Você também pode indicar o método que quer usar.

### Instalação no Linux ou WSL

Para usar em todos os projetos, execute uma vez em uma pasta onde queira manter o clone. O link simbólico acompanha as atualizações do repositório.

```bash
git clone https://github.com/mamura/skills.git mamura-skills
mkdir -p "$HOME/.agents/skills"
ln -s "$PWD/mamura-skills/business/problem-solving" "$HOME/.agents/skills/problem-solving"
```

Se já tiver o clone, entre na raiz dele e use `$PWD/business/problem-solving` como origem do link. Para uso em um único projeto, coloque a pasta inteira em `.agents/skills/problem-solving/` na raiz do projeto.

### Exemplos

```text
$problem-solving Tenho duas semanas para lançar o MVP.
O mapa funciona, mas ainda faltam busca, filtros e favoritos.
Como definir o que entra na primeira entrega?
```

```text
$problem-solving Use Ishikawa para investigar por que o tempo
de resposta da busca dobra nos horários de pico.
```

No primeiro caso, espere uma proposta de escopo que considere o objetivo mínimo do lançamento. No segundo, espere hipóteses e verificações para distinguir as causas.

Veja os [cenários de avaliação](tests/problem-solving.md) para experimentar a seleção automática e conferir os cálculos.
