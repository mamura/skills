# Skills para assistentes de IA

[![Licença MIT](https://img.shields.io/badge/Licen%C3%A7a-MIT-3054AB)](./LICENSE) [![Agent Skills](https://img.shields.io/badge/Agent_Skills-padr%C3%A3o_aberto-132447)](https://agentskills.io/specification)

Uma skill é uma pasta de instruções que ensina o assistente a realizar uma tarefa. Você instala uma vez e pode usá-la em conversas diferentes, sem repetir o procedimento inteiro a cada pedido.

## [Problem Solving](./business/problem-solving/)

Descreva uma decisão, um problema recorrente ou um plano que precisa sair do papel. A skill orienta o assistente a escolher entre **22 métodos** e explicar quais dados sustentam a recomendação.

> Recebemos 1.000 pedidos por dia. A equipe consegue separar 1.200, conferir 850, embalar 1.100 e expedir 1.300. Vale contratar mais gente para a separação?

Nesse exemplo, a conferência limita a saída a 850 pedidos por dia. Com demanda constante, a fila cresce em 150 pedidos por dia. Antes de contratar, vale medir onde os pedidos se acumulam e testar uma mudança na conferência.

**[Baixar problem-solving.zip](https://github.com/mamura/skills/raw/refs/heads/master/dist/problem-solving.zip)** · [Como instalar e testar](./business/problem-solving/#instalação) · [Ver os 22 métodos](./business/problem-solving/#métodos)

O ZIP contém só a skill e seus guias. Se preferir, consulte as [instruções do agente](./business/problem-solving/SKILL.md) antes de instalar.

## [Niche Benchmark](./content/niche-benchmark/)

Descubra nichos de conteúdo ou avalie um nicho já definido para YouTube e TikTok. A skill organiza pesquisa pública, padrões editoriais, viabilidade de produção, monetização e riscos em um relatório Markdown e um perfil JSON.

[Como instalar e usar](./content/niche-benchmark/#instalação) · [Contrato JSON](./content/niche-benchmark/schemas/niche-profile.schema.json) · [Cenários de teste](./tests/niche-benchmark.md)

## Como contribuir

Para relatar um resultado inesperado, [abra uma issue](https://github.com/mamura/skills/issues/new) com a ferramenta usada, o pedido, a resposta esperada e o que aconteceu. Remova informações pessoais e dados confidenciais.

Para adicionar uma skill ao catálogo, siga o padrão [Agent Skills](https://agentskills.io/specification).

1. Crie `<categoria>/<nome-da-skill>/SKILL.md`. Use letras minúsculas e hífens. O campo `name` deve corresponder ao nome da pasta.
2. Em `description`, indique quando usar a skill e quando dispensá-la. Mantenha o procedimento principal curto e coloque guias opcionais em `references/`.
3. Documente instalação e exemplos no README da pasta. Se necessário, inclua metadados de interface em `agents/openai.yaml`.
4. Registre pedidos, resultados esperados e casos em que a skill deve ficar inativa em `tests/<nome-da-skill>.md`. Veja os [cenários de Problem Solving](./tests/problem-solving.md).
5. Teste os exemplos, atualize o catálogo e gere novamente o pacote se a skill mudou.

Para gerar o ZIP de Problem Solving com Python 3, execute na raiz do repositório.

```bash
python3 scripts/package_problem_solving.py
```

## Validação local

Na raiz do clone, com Python 3.12 e o ambiente virtual ativo, execute:

```bash
python -m pip install -r scripts/requirements.txt
python scripts/validate.py business/problem-solving
python scripts/validate.py content/niche-benchmark
python scripts/validate.py --check-zip
python -m pytest -q tests/validator
```

Sem argumentos, o validador procura pastas em `<categoria>/<skill>`. Ele verifica estrutura, nome, frontmatter, configuração opcional do agente, arquivos de destino dos links Markdown locais e referências. Guias sem link direto no SKILL.md geram avisos. Erros retornam código 1. Links externos e âncoras não são verificados.

A opção `--check-zip` compara o conteúdo do ZIP de Problem Solving com os originais e a licença. Se as fontes mudarem, gere o ZIP novamente antes de enviar as alterações. A validação estrutural não mede a qualidade das respostas do agente.

Para validar um perfil JSON produzido pela Niche Benchmark e gerar seu pacote:

```bash
python scripts/validate_profile.py caminho/para/perfil.json
python scripts/package_skill.py content/niche-benchmark
```

O validador de perfis verifica o contrato e regras determinísticas de integridade. Ele não verifica a veracidade das fontes, a qualidade da pesquisa ou a equivalência com o relatório Markdown. O ZIP inclui o schema e as referências necessárias à execução e é publicado como artefato no GitHub Actions.
