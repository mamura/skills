# Niche Benchmark

![Niche Benchmark • Descubra e avalie nichos de conteúdo com IA](./cover.webp)

[![Licença MIT](https://img.shields.io/badge/Licen%C3%A7a-MIT-3054AB)](../../LICENSE) [![2 modos de operação](https://img.shields.io/badge/Modos-2-CBEF30)](#modos-de-operação) [![Agent Skills](https://img.shields.io/badge/Agent_Skills-padr%C3%A3o_aberto-132447)](https://agentskills.io/specification)

[Ler o SKILL.md](./SKILL.md) · [Consultar o JSON Schema](./schemas/niche-profile.schema.json) · [Como instalar](#instalação)

Quer começar a produzir conteúdo para o YouTube ou TikTok, mas ainda não sabe qual nicho escolher? Já definiu um nicho e quer entender quais canais são referências, como produzem seus conteúdos e quais desafios você encontrará?

A Niche Benchmark orienta o assistente a pesquisar, comparar e avaliar nichos de conteúdo utilizando evidências públicas. O objetivo é ajudar você a tomar decisões antes de investir tempo e recursos na produção.

A skill pode ser utilizada de maneira independente ou como uma etapa inicial de um workflow de planejamento e produção de conteúdo.

## Instalação

A skill está disponível no repositório [mamura/skills](https://github.com/mamura/skills).

### Codex e Claude Code

Baixe ou clone o repositório e copie a pasta `content/niche-benchmark` inteira para o diretório de skills da ferramenta.

Escolha apenas um escopo de instalação por ferramenta para evitar cópias duplicadas.

| Ferramenta | Todos os projetos | Na raiz de um projeto | Como chamar |
| --- | --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/` | `.agents/skills/` | `$niche-benchmark` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `.claude/skills/` | `/niche-benchmark` |

Confira se a instalação preservou a estrutura da pasta, incluindo o `SKILL.md`, o diretório `references/` e o diretório `schemas/`.

Abra uma nova sessão e utilize o comando indicado na tabela antes do seu pedido.

### Alternativa para quem usa Git no Linux ou WSL

Se preferir acompanhar as atualizações pelo Git, utilize um link simbólico em vez de copiar a pasta.

Execute os comandos em um diretório onde queira armazenar o repositório. Se já possuir um clone, entre na raiz dele e pule os dois primeiros comandos.

```bash
git clone https://github.com/mamura/skills.git mamura-skills
cd mamura-skills
destino="$HOME/.agents/skills"  # Para Claude Code, use "$HOME/.claude/skills"
mkdir -p "$destino"
ln -sT "$PWD/content/niche-benchmark" "$destino/niche-benchmark"
```

Se o destino já existir, confira a instalação anterior antes de continuar.

Para atualizar a skill, execute na raiz do clone:

```bash
git pull --ff-only
```

### Requisitos de pesquisa

A skill não exige credenciais de API, serviços pagos de análise ou integrações específicas com o YouTube e o TikTok.

Entretanto, uma pesquisa completa depende das ferramentas de pesquisa e leitura de páginas disponíveis no assistente.

Quando o acesso a informações públicas for limitado, a skill deverá informar essa limitação, solicitar evidências adicionais quando necessário e evitar conclusões sem sustentação.

## Primeiro teste

Copie o pedido abaixo em uma nova conversa depois de chamar a skill.

```text
Sou desenvolvedor de software e quero começar um canal no YouTube
e no TikTok.

Tenho conhecimento em programação, engenharia de software e
inteligência artificial.

Posso dedicar cinco horas por semana à produção, prefiro não
aparecer nos vídeos e gostaria de utilizar ferramentas gratuitas
sempre que possível.

Ainda não defini meu nicho. Quais opções fazem sentido para
o meu perfil?
```

### Como conferir a resposta

A skill deverá iniciar o modo Niche Discovery, considerando os conhecimentos, objetivos, recursos e restrições informados.

Observe se o assistente:

- Identifica diferentes nichos compatíveis com o perfil apresentado.
- Pesquisa sinais de demanda e referências existentes.
- Compara as alternativas utilizando critérios consistentes.
- Considera o tempo disponível e a complexidade da produção.
- Identifica oportunidades, riscos e limitações.
- Apresenta evidências e fontes para sustentar suas conclusões.
- Recomenda uma ou mais alternativas sem garantir resultados.

A recomendação não deve ser tratada como uma decisão já tomada pelo usuário.

Se você escolher um dos nichos, poderá solicitar um benchmark mais aprofundado.

## Modos de operação

A skill possui dois modos de operação. O assistente seleciona o modo mais adequado de acordo com o pedido e as informações disponíveis.

### Niche Discovery

Utilize quando ainda não tiver um nicho definido ou precisar comparar diferentes oportunidades.

A skill considera:

- Interesses e conhecimentos.
- Experiência profissional.
- Objetivos de conteúdo.
- Público pretendido.
- Ferramentas e recursos.
- Disponibilidade para produção.
- Oportunidades de monetização.

Os nichos candidatos são pesquisados e comparados segundo os seguintes critérios:

| Critério | O que é avaliado |
| --- | --- |
| Creator Alignment | Compatibilidade com o perfil e os objetivos do criador. |
| Audience Demand | Sinais observáveis de interesse do público. |
| Competition Intensity | Presença e características dos concorrentes. |
| Differentiation Potential | Possibilidades de oferecer valor distinto. |
| Production Feasibility | Compatibilidade com os recursos disponíveis. |
| Content Sustainability | Possibilidade de produzir conteúdo relevante continuamente. |
| Monetization Potential | Modelos de monetização plausíveis e condições aplicáveis. |
| Risk Exposure | Riscos legais, operacionais e relacionados às plataformas. |

O resultado é uma comparação fundamentada das alternativas e uma recomendação para os próximos passos.

### Niche Benchmark

Utilize quando já tiver escolhido um nicho ou quiser investigar uma oportunidade específica.

A skill pesquisa e analisa:

- Canais e perfis de referência.
- Publicações recentes e candidatas a alto desempenho.
- Indicadores públicos de desempenho.
- Padrões editoriais e formatos de conteúdo.
- Oportunidades de diferenciação.
- Viabilidade de produção.
- Requisitos de monetização.
- Políticas das plataformas e direitos de uso comercial.
- Riscos e limitações.

Os resultados ajudam a formular hipóteses de conteúdo e definir uma abordagem inicial de validação, sem estabelecer garantias de crescimento ou monetização.

## Outros exemplos

- **Validar um nicho definido**  
  “Faça um benchmark do nicho de inteligência artificial aplicada a pequenos negócios no YouTube Shorts e TikTok, considerando o público brasileiro.”

- **Comparar oportunidades**  
  “Estou em dúvida entre educação financeira, produtividade e tecnologia. Tenho seis horas por semana para produzir conteúdo. Compare esses nichos considerando demanda, concorrência, viabilidade e monetização.”

- **Avaliar produção sem aparecer nos vídeos**  
  “Quero produzir vídeos educativos sobre ciência sem aparecer na câmera. Investigue referências, formatos e os recursos necessários para manter uma produção consistente.”

- **Investigar viabilidade econômica**  
  “Avalie o nicho de história e curiosidades para vídeos curtos. Considere ferramentas de inteligência artificial, custos de produção, licenças comerciais e políticas de monetização.”

- **Aproveitar uma pesquisa anterior**  
  “Utilize o perfil JSON que gerei anteriormente para aprofundar o benchmark do nicho selecionado, verificando se as evidências continuam atualizadas.”

## Plataformas

| Plataforma | Formatos prioritários |
| --- | --- |
| YouTube | Vídeos tradicionais e YouTube Shorts. |
| TikTok | Vídeos e outros formatos relevantes para o objetivo da pesquisa. |

A pesquisa pode incluir outros formatos disponíveis nessas plataformas quando forem relevantes para o nicho.

As métricas são analisadas separadamente, respeitando as características de cada plataforma e a comparabilidade das publicações.

## Resultados

A skill gera dois artefatos complementares quando a ferramenta utilizada permite criar arquivos.

### Relatório Markdown

Documento destinado à leitura humana, contendo as principais conclusões, evidências, fontes, recomendações e limitações da pesquisa.

A estrutura do relatório varia de acordo com o modo de operação.

No Niche Discovery, o relatório apresenta principalmente a comparação dos nichos candidatos e a recomendação.

No Niche Benchmark, apresenta os canais de referência, a análise de desempenho, os padrões editoriais, a viabilidade de produção, as condições de monetização, os riscos e as hipóteses de conteúdo.

### Perfil JSON

Documento estruturado destinado à integração com aplicações, agentes e workflows de produção de conteúdo.

O perfil utiliza um contrato definido em [JSON Schema](./schemas/niche-profile.schema.json), preservando a relação entre fontes, evidências, métricas, conclusões e recomendações.

Os dois artefatos são produzidos a partir das mesmas informações, evitando divergências entre os resultados.

Os arquivos seguem as seguintes convenções de nomenclatura:

| Modo | Arquivos |
| --- | --- |
| Niche Discovery | `niche-discovery-<YYYY-MM-DD>.md` e `.json` |
| Niche Benchmark | `benchmark-<niche>-<YYYY-MM-DD>.md` e `.json` |

Quando a criação de arquivos não estiver disponível, os resultados deverão ser apresentados diretamente na conversa.

## Metodologia

A skill segue uma organização baseada em Progressive Disclosure. O assistente consulta as referências especializadas conforme a etapa de pesquisa e análise.

| Referência | Responsabilidade |
| --- | --- |
| [Niche Discovery](./references/niche-discovery.md) | Identificar, pesquisar e comparar nichos candidatos. |
| [YouTube Data Collection](./references/collection-youtube.md) | Orientar a coleta de evidências do YouTube. |
| [TikTok Data Collection](./references/collection-tiktok.md) | Orientar a coleta de evidências do TikTok. |
| [Data Confidence](./references/data-confidence.md) | Avaliar a confiabilidade, precisão e rastreabilidade das evidências. |
| [Performance Metrics](./references/metrics.md) | Calcular indicadores e estabelecer comparações de desempenho. |
| [Content Patterns](./references/content-patterns.md) | Identificar padrões editoriais e formular hipóteses de conteúdo. |
| [Monetization](./references/monetization.md) | Avaliar monetização, políticas, licenciamento e custos. |
| [Report Template](./references/report-template.md) | Organizar e verificar os resultados da pesquisa. |
| [JSON Schema](./schemas/niche-profile.schema.json) | Definir o contrato estruturado dos dados. |

As [instruções principais](./SKILL.md) coordenam a execução das etapas e determinam quais referências devem ser utilizadas.

## Integridade das informações

A skill foi projetada para distinguir:

- Fatos observados.
- Informações declaradas por terceiros.
- Indicadores calculados.
- Interpretações.
- Premissas.
- Recomendações.

Os indicadores quantitativos devem estar associados às suas fontes, datas de coleta, níveis de precisão e confiança.

Informações indisponíveis não devem ser inventadas ou representadas como zero.

Resultados observados em uma amostra não devem ser apresentados como representativos de todo o mercado sem evidências suficientes.

Requisitos de monetização e políticas das plataformas devem ser consultados em fontes oficiais e atualizados quando necessário.

## Limitações

A Niche Benchmark não garante audiência, crescimento, viralização, monetização ou retorno financeiro.

A qualidade dos resultados depende da disponibilidade das fontes públicas, das ferramentas de pesquisa utilizadas e da qualidade das evidências coletadas.

A skill não é responsável por:

- Analisar métricas privadas de canais.
- Definir temas específicos para cada publicação.
- Criar calendários editoriais detalhados.
- Escrever roteiros completos.
- Criar storyboards.
- Produzir ou editar vídeos.
- Publicar conteúdo.
- Gerenciar campanhas publicitárias.

Essas atividades podem ser realizadas por workflows especializados utilizando os resultados desta pesquisa.

## ContentFlow

A Niche Benchmark faz parte de uma iniciativa maior chamada ContentFlow, voltada à automação assistida por inteligência artificial de processos de produção de conteúdo.

A skill foi projetada para funcionar de maneira independente, sem exigir o ContentFlow ou qualquer outra aplicação específica.

Seu perfil JSON permite que os resultados sejam utilizados como entrada para diferentes workflows e ferramentas.

## Contribuições

Encontrou um resultado inesperado, uma inconsistência metodológica ou uma fonte desatualizada?

[Abra uma issue](https://github.com/mamura/skills/issues/new) informando:

- A ferramenta utilizada.
- O pedido apresentado à skill.
- O resultado obtido.
- O comportamento esperado.
- As evidências relevantes, quando disponíveis.

Remova informações pessoais e dados confidenciais antes de compartilhar os exemplos.

## Licença

Este projeto está disponível sob a [Licença MIT](../../LICENSE).

## Validação dos resultados

Na raiz do clone do repositório, com Python 3.12 e as dependências instaladas:

```bash
python -m pip install -r scripts/requirements.txt
python scripts/validate_profile.py caminho/para/perfil.json
```

Use `--structural-only` para verificar apenas o contrato JSON. A execução padrão também verifica regras determinísticas de integridade, como referências entre registros, cobertura e consistência de alguns cálculos.

Veja os [cenários de teste](../../tests/niche-benchmark.md). Os exemplos automatizados são fictícios e não representam resultados de pesquisa. A qualidade das evidências, a adequação metodológica e a consistência entre relatório e perfil exigem revisão.

Para gerar o ZIP de instalação:

```bash
python scripts/package_skill.py content/niche-benchmark
```

O pacote fica em `dist/niche-benchmark.zip`. Ele também é disponibilizado como artefato nas execuções bem-sucedidas do GitHub Actions.
