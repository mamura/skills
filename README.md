# Skills

Coleção de skills para assistentes de IA. Cada skill é uma pasta com um `SKILL.md` (instruções e metadados) e, quando necessário, guias de apoio carregados sob demanda.

As skills seguem o padrão aberto Agent Skills. Por isso funcionam no Claude (claude.ai e Claude Code) e em outras ferramentas compatíveis.

## Skills disponíveis

| Skill | Categoria | O que faz | Pasta |
| --- | --- | --- | --- |
| [problem-solving](./business/problem-solving) | Negócios | Recebe um problema ou decisão em linguagem natural, escolhe entre 22 metodologias (5 Porquês, Ishikawa, Pareto, RICE, SWOT, Pré-mortem, entre outras) e entrega análise, recomendação e próximos passos. | `business/problem-solving` |

Cada skill tem um README próprio na sua pasta, com métodos, exemplos de uso e detalhes de instalação específicos.

## Estrutura do repositório

```
.
├── README.md                  # este arquivo: índice e convenções
├── <categoria>/
│   └── <nome-da-skill>/
│       ├── SKILL.md           # instruções e metadados (obrigatório)
│       ├── README.md          # documentação da skill
│       ├── references/        # guias carregados sob demanda
│       └── agents/            # arquivos de interface por ferramenta (opcional)
└── tests/
    └── <nome-da-skill>.md     # cenários de avaliação da skill
```

## Instalação

Escolha a skill na tabela acima e use um dos caminhos abaixo, trocando `<categoria>` e `<skill>` pelos nomes da pasta.

### Link simbólico (Linux ou WSL)

O link acompanha as atualizações do repositório: basta um `git pull` para atualizar a skill.

```bash
git clone https://github.com/mamura/skills.git mamura-skills
mkdir -p "$HOME/.agents/skills"
ln -s "$PWD/mamura-skills/<categoria>/<skill>" "$HOME/.agents/skills/<skill>"
```

Para usar em um único projeto, copie a pasta da skill para `.agents/skills/<skill>/` na raiz do projeto.

### Claude Code

O Claude Code procura skills em `~/.claude/skills/` (todos os projetos) ou em `<projeto>/.claude/skills/` (um projeto). Use o mesmo método do link simbólico apontando para uma dessas pastas:

```bash
mkdir -p "$HOME/.claude/skills"
ln -s "$PWD/mamura-skills/<categoria>/<skill>" "$HOME/.claude/skills/<skill>"
```

Depois, chame a skill com `/<skill>` ou descreva o problema normalmente.

### Claude.ai

1. Gere o ZIP da skill, com a pasta da skill na raiz do arquivo:

   ```bash
   cd mamura-skills/<categoria>
   zip -r <skill>.zip <skill>
   ```

2. Abra [claude.ai/plugins](https://claude.ai/plugins), use **Add** e escolha **Upload plugin** (que também aceita ZIPs de skills).
3. Confirme que a skill está ativada em "Your plugins".

Em planos Team e Enterprise, um administrador pode precisar liberar skills ou o upload. As skills personalizadas não sincronizam entre as superfícies do Claude, então quem usa claude.ai e Claude Code precisa instalar nos dois.

## Convenções

- **Nome:** a pasta da skill usa letras minúsculas e hífens, e é igual ao campo `name` do `SKILL.md`.
- **Frontmatter:** use somente campos do padrão Agent Skills (`name`, `description` e, se necessário, `license`, `compatibility` e `metadata`). O upload no claude.ai e o empacotamento falham com campos desconhecidos.
- **Descrição:** diga o que a skill faz e quando usá-la, citando as situações e as expressões que o usuário usaria. É a descrição que faz a skill ser acionada.
- **Tamanho:** mantenha o `SKILL.md` enxuto (idealmente abaixo de 500 linhas) e coloque o conteúdo detalhado em `references/`, com links claros dizendo quando ler cada arquivo.
- **Documentação:** cada skill tem um `README.md` na própria pasta. Este README da raiz só indexa e define convenções.
- **Testes:** cada skill tem um arquivo em `tests/` com pedidos de exemplo (incluindo casos ambíguos e casos em que a skill não deve ser acionada) e o resultado esperado.

## Como adicionar uma nova skill

1. Crie a pasta `<categoria>/<nome-da-skill>/` com o `SKILL.md`.
2. Escreva a descrição de forma que o acionamento seja confiável (veja as convenções acima).
3. Acrescente guias em `references/` se a skill tiver conteúdo que não precisa estar sempre em contexto.
4. Escreva o `README.md` da skill: o que faz, instalação específica (se houver) e exemplos de uso.
5. Se for usar em outras ferramentas, acrescente os arquivos de interface em `agents/` (por exemplo, `agents/openai.yml`).
6. Crie `tests/<nome-da-skill>.md` e rode os cenários antes de publicar.
7. Acrescente uma linha na tabela "Skills disponíveis" deste README.

## Licença
