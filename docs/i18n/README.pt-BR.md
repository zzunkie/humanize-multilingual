# humanize-multilingual

[English](../../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-Hans.md) | [繁體中文](README.zh-Hant.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | **Português (BR)**

Um pacote de skills para agentes de código com dois verificadores equivalentes em **Python (sem dependências externas)** e **Rust (binário único)** para remover cacoetes de IA, calques do inglês e vazamentos regionais em **9 idiomas × 7 gêneros**:

- **9 idiomas**: `en` · `ko` · `ja` · `zh-Hans` · `zh-Hant` · `es` · `de` · `fr` · `pt-BR`
- **7 gêneros**: `ui` · `sns` · `deck` · `blog` · `email` · `report` · `docs`

Funciona no **Claude Code**, **Codex**, **Antigravity CLI** e **Cursor**. Construído a partir de fluxos reais de revisão multilíngue e pesquisas em comunidades nativas sobre padrões de escrita de IA em cada idioma.

## Como funciona

A ferramenta não sai substituindo palavras no escuro nem reduz todo texto ao mesmo tom seco. O princípio é **preservar o propósito de cada gênero e cortar apenas os cacoetes de IA**: em posts sociais (`sns`), troca CTAs copiados e colados por uma pergunta ligada ao tema em vez de eliminar o convite à conversa; em apresentações (`deck`), resume ressalvas defensivas em uma nota curta e factual. O fluxo funciona em três passos:

1. **Varredura inicial (`scan`)**: o verificador em Python ou Rust lê o arquivo (pulando blocos de código e código inline) e aponta alertas `warn` (clichês de IA, calques do inglês, termos de português europeu em textos PT-BR e tiques do gênero) e avisos `info` (sinais de estilo ligados ao contexto) com o número exato da linha. Nenhum arquivo é alterado nessa etapa.
2. **Reescrita consciente do gênero**: seu agente de código lê tanto [`rules/pt-BR.md`](../../rules/pt-BR.md) (ou o idioma desejado) quanto [`genres/<genre>.md`](../../genres/sns.md) junto com o relatório do scan, e reescreve o texto para combinar com o idioma e com o formato.
3. **Nova varredura e checagem de fidelidade (`scan` + `fidelity`)**: rodar `scan --lang <code|auto> --genre <genre>` verifica se restam alertas, e `fidelity <original> <rewritten>` confere se números, URLs, notas de rodapé, blocos de código, campos YAML `slug`/`date`, chaves JSON e placeholders `{n}` permaneceram intactos. Os dois comandos retornam código `1` quando há violação, prontos para CI ou hooks de pre-commit.

## Exemplos em português do Brasil

Cada exemplo abaixo preserva exatamente os mesmos fatos, o mesmo escopo e os mesmos números (`fidelity` PASS) enquanto ajusta o tom para cada gênero.

### 1. Texto de produto e interface (`--genre ui`)

Antes:

```text
Título: Espaço leve com experiência fluida para o utilizador aceder aos ficheiros no mesmo ecrã.
Estado vazio: Ainda não existem projetos. Crie um agora para desbloquear todo o potencial sem esforço!
Erro: Ocorreu um erro inesperado. Por favor, tente novamente mais tarde.
```

Depois:

```text
Título: Espaço leve para o usuário acessar os arquivos na mesma tela.
Estado vazio: Nenhum projeto por enquanto. Abra uma pasta para iniciar sua primeira tarefa.
Erro: Não foi possível salvar o pedido. Tente de novo em instantes.
```

Por que mudou: trocamos os termos de português europeu (`utilizador` → `usuário`, `aceder` → `acessar`, `ficheiros` → `arquivos`, `ecrã` → `tela`), cortamos clichês promocionais (`experiência fluida`, `desbloquear todo o potencial`, `sem esforço`) e substituímos o erro genérico (`Ocorreu um erro inesperado`) por ações diretas.

### 2. Post social (`--genre sns` · LinkedIn, X, Threads)

Antes:

```text
Sendo bem sincero. 🚀
Quando a produtividade do time trava, não se trata apenas de volume de trabalho, mas sim de reuniões recorrentes desnecessárias.

Fundamentalmente, trocar 4 reuniões semanais por documentos assíncronos economizou 3 horas por pessoa toda semana, confirmando que ter regras claras desempenha um papel crucial para decidir mais rápido:
✨ Cancelar reuniões sem pauta escrita
✨ Registrar decisões em um documento de 5 linhas
✨ Manter dúvidas na thread do documento

Trabalhe de forma mais inteligente, não mais dura. O que você acha? Conta nos comentários! 👇
```

O que o verificador aponta:

```text
$ humanize-check scan --lang pt-BR --genre sns sns-rascunho.md
sns-rascunho.md:1 [pt-BR/GENRE-SNS-02/warn] 'Sendo bem sincero' -> Theatrical SNS opener; open directly with the concrete event, result, or observation.
sns-rascunho.md:2 [pt-BR/PT-06/warn] 'não se trata apenas de volume de trabalho, mas sim de' -> Contraste artificial ou introdução/fechamento mecânico de IA.
sns-rascunho.md:4 [pt-BR/PT-01/warn] 'Fundamentalmente' -> Expressão batida de IA em português.
sns-rascunho.md:4 [pt-BR/PT-03/info] ', confirmando que' -> Gerundismo raso no fim da frase; considere dividir a frase.
sns-rascunho.md:4 [pt-BR/PT-04/warn] 'desempenha um papel crucial' -> Abertura clichê ou metáfora inflada de IA.
sns-rascunho.md:9 [pt-BR/GENRE-SNS-01/warn] 'Conta nos comentários' -> Copy-paste CTA cliché; keep engagement by replacing it with a specific question tied to the post.
Summary: 5 warn, 1 info across 1 file(s).
```

Depois de reescrever com [`rules/pt-BR.md`](../../rules/pt-BR.md) + [`genres/sns.md`](../../genres/sns.md):

```text
Trocar 4 reuniões semanais por documentos assíncronos curtos liberou 3 horas por pessoa toda semana.

Mantivemos três regras simples: sem pauta escrita não há reunião, decisões vão para um documento de 5 linhas e dúvidas ficam na própria thread.

Cortar essas reuniões acelerou as decisões logo na primeira semana. Qual reunião recorrente o seu time cortou primeiro?
```

Por que mudou: removemos a abertura teatral (`Sendo bem sincero. 🚀`), o contraste artificial (`não se trata apenas de ... mas sim de`), a lista com emojis e o slogan (`Trabalhe de forma mais inteligente, não mais dura`), trocando o CTA genérico (`Conta nos comentários!`) por uma pergunta ligada ao post em vez de apagar a conversa.

Verificação após a edição:

```text
$ humanize-check scan --lang pt-BR --genre sns --strict sns-final.md
PASS: 0 findings across 1 file(s).

$ humanize-check fidelity sns-rascunho.md sns-final.md
PASS: fidelity invariants preserved.
```

### 3. Proposta / slide de apresentação (`--genre deck`)

Antes:

```text
Título: Iniciativa de otimização de latência de API: impacto esperado do cache na borda
Corpo: Nos horários de pico, 38% das requisições do catálogo ultrapassam 800 ms. Esta solução abrangente adiciona sem esforço cache na borda para a fatia de 64% de tráfego somente leitura.
Rodapé: Nota: os números refletem uma amostra de 30 dias em homologação e não são metas garantidas em produção. O prazo de rollout de 2 semanas pode variar conforme a prontidão da infraestrutura.
```

Depois:

```text
Título: 38% das requisições do catálogo no pico passam de 800 ms. O cache na borda cobre a fatia de 64% somente leitura.
Corpo: O pico no catálogo deixa as páginas de checkout mais lentas. Guardar em cache na borda as respostas somente leitura mantém a mediana abaixo de 120 ms.
Rodapé: Amostra de 30 dias em homologação · rollout padrão em 2 semanas.
```

Por que mudou: transformamos o título com dois-pontos em uma conclusão direta, cortamos clichês B2B (`solução abrangente`, `sem esforço`) e condensamos ressalvas defensivas (`não são metas garantidas em produção`, `pode variar conforme`) em uma única linha factual.

## Gêneros suportados (`--genre`)

| Gênero | Guia | Propósito preservado | O que é cortado |
| --- | --- | --- | --- |
| `ui` | [genres/ui.md](../../genres/ui.md) | Rótulos curtos, próxima ação clara | Calques literais de interface, erros burocráticos, estados vazios empolgados demais |
| `sns` | [genres/sns.md](../../genres/sns.md) | Tom conversacional, pergunta contextual para gerar resposta | Aberturas teatrais, listas com emojis, falsos contrastes, CTAs copiados e colados |
| `deck` | [genres/deck.md](../../genres/deck.md) | Afirmações diretas, notas factuais de escopo | Títulos com subtítulo após dois-pontos, ressalvas defensivas, enchimento B2B |
| `blog` | [genres/blog.md](../../genres/blog.md) | Voz autoral, argumento completo e medições | Introduções de apostila, sujeitos inanimados, parágrafos de fechamento forçados |
| `email` | [genres/email.md](../../genres/email.md) | Tom educado, pedido explícito e prazo | Aberturas prontas (`Espero que este e-mail o encontre bem`), encerramentos servis |
| `report` | [genres/report.md](../../genres/report.md) | Conclusão primeiro (BLUF), responsáveis e datas | Avaliações vagas (`progresso positivo de modo geral`), passiva evasiva |
| `docs` | [genres/docs.md](../../genres/docs.md) | Comandos exatos, padrões e restrições | Adjetivos promocionais (`poderoso e intuitivo`), introduções motivacionais |

## O que vem no repositório

- [`SKILL.md`](../../SKILL.md): invariantes compartilhados de edição e roteamento em **9 idiomas × 7 gêneros**.
- [`rules/patterns.json`](../../rules/patterns.json): fonte única com **83 regras regex** (11 regras comuns, incluindo 8 por gênero, mais 72 específicas para os 9 idiomas), usada igualmente pelo Python e pelo Rust.
- [`rules/<lang>.md`](../../rules/pt-BR.md) e [`genres/<genre>.md`](../../genres/ui.md): guias originais de estilo para cada idioma e cada gênero de documento.
- [`scripts/check_humanize.py`](../../scripts/check_humanize.py): CLI em Python 3 usando apenas a biblioteca padrão, pronto para rodar localmente sem instalar pacotes.
- [`cli/`](../../cli/) (`humanize-check`): CLI autônomo em Rust (`regex`, `serde`, `serde_json`) que embute `rules/patterns.json` na compilação e mantém paridade de saída com o script Python (validada em CI).
- [`install.sh`](../../install.sh): instala o skill (`SKILL.md`, `rules/`, `genres/`, `scripts/`) em `~/.agents/skills/humanize-multilingual` e cria symlinks nas pastas de agentes encontradas (`--uninstall` remove tudo de forma limpa).

## Início rápido

### 1. Instalar o skill para agentes (funciona direto com Python 3)

```bash
git clone https://github.com/zzunkie/humanize-multilingual.git
cd humanize-multilingual
./install.sh
```

Rode o verificador Python direto no terminal ou peça ao seu agente para usar `humanize-multilingual`:

```bash
# Escanear um arquivo ou pasta filtrando por idioma e gênero
python3 scripts/check_humanize.py scan --lang pt-BR --genre sns post.md
python3 scripts/check_humanize.py scan --lang auto --genre ui i18n/

# Conferir se a edição preservou todos os invariantes
python3 scripts/check_humanize.py fidelity original.md rewritten.md
```

### 2. Opcional: instalar o CLI autônomo em Rust (`humanize-check`)

```bash
cargo install --path cli
```

O binário aceita exatamente as mesmas flags (`--lang`, `--genre`, `--json`, `--strict`, `--patterns`) do script Python:

```bash
humanize-check scan --lang pt-BR --genre deck slides.md
humanize-check scan --lang auto --genre docs docs/
humanize-check fidelity original.md rewritten.md
```

### 3. Opcional: adicionar seu próprio estilo

Coloque suas regras de escrita em `~/.agents/skills/humanize-multilingual/personal/`. O skill lê `<idioma>.md` (por exemplo, `pt-BR.md`) depois dos guias incluídos e faz uma segunda varredura com `patterns.json`, no mesmo formato de [`rules/patterns.json`](../../rules/patterns.json). A pasta é mantida ao reinstalar e com `--uninstall`, e o Git a ignora.

## Idiomas suportados (`--lang`)

O arquivo [`rules/patterns.json`](../../rules/patterns.json) reúne **83 regras**: **11 regras comuns** (3 gerais e 8 por gênero) e **72 regras específicas** distribuídas nos 9 idiomas.

| Idioma | Código | README traduzido | Guia de regras | Regras (`patterns.json`) | Foco principal |
| --- | --- | --- | --- | --- | --- |
| Inglês | `en` | [README.md](../../README.md) | [rules/en.md](../../rules/en.md) | 8 | Verbos inflados, rodeios de cópula, marcadores de discurso 2025-2026, autoridade vaga, caudas participiais |
| Coreano | `ko` | [한국어](README.ko.md) | [rules/ko.md](../../rules/ko.md) | 17 | Calques `~에 있어서`, sujeitos inanimados, passiva dupla, aberturas de apostila, fórmulas de contraste |
| Japonês | `ja` | [日本語](README.ja.md) | [rules/ja.md](../../rules/ja.md) | 8 | Finais evasivos (`ではないでしょうか`), calques `静かに無視`, `〜することができます`, excesso de `あなた` |
| Chinês simplificado | `zh-Hans` | [简体中文](README.zh-Hans.md) | [rules/zh-Hans.md](../../rules/zh-Hans.md) | 7 | `不是……而是……`, aberturas de falsa franqueza, jargões vazios (`底层逻辑`/`抓手`), `进行+verbo`, `在当地` |
| Chinês tradicional (Taiwan) | `zh-Hant` | [繁體中文](README.zh-Hant.md) | [rules/zh-Hant.md](../../rules/zh-Hant.md) | 5 | Muletas de IA e 29 filtros terminológicos China continental para Taiwan (`代碼`→`程式碼`, `緩存`→`快取`) |
| Espanhol | `es` | [Español](README.es.md) | [rules/es.md](../../rules/es.md) | 7 | Calques do inglês (`APIs`, `sumérgete`, `desbloquear potencial`), falsas dicotomias, gerúndios de posterioridade |
| Alemão | `de` | [Deutsch](README.de.md) | [rules/de.md](../../rules/de.md) | 6 | `nahtlos`/`Wandteppich`/`facettenreich`, aberturas genéricas, nominalização pesada |
| Francês | `fr` | [Français](README.fr.md) | [rules/fr.md](../../rules/fr.md) | 7 | `faire du sens`, `adresser un problème`, `pierre angulaire`, enchimento de dissertação, contrastes binários |
| Português do Brasil | `pt-BR` | [Português (BR)](README.pt-BR.md) | [rules/pt-BR.md](../../rules/pt-BR.md) | 7 | `divisor de águas`/`mergulhar`, vazamentos PT-PT (`ficheiro`/`utilizador`/`ecrã`), gerundismo final |

## Testes

```bash
cargo test --manifest-path cli/Cargo.toml
cargo build --manifest-path cli/Cargo.toml
python3 -m unittest discover -s tests -v
```

`tests/test_checker.py` roda os testes unitários em Python e a checagem de paridade entre Python e Rust (incluindo todos os filtros `--genre`) sempre que `cli/target/debug/humanize-check` estiver compilado.

## Créditos e licença

Todos os arquivos de regras, guias de gênero, scripts, código Rust e testes deste repositório foram escritos do zero. Veja [CREDITS.md](../../CREDITS.md) para consultar os projetos open source monolíngues e discussões de comunidades nativas que orientaram este pacote.

Distribuído sob a [Licença MIT](../../LICENSE).
