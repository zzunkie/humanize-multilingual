# humanize-multilingual

[English](../../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-Hans.md) | [繁體中文](README.zh-Hant.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | **Português (BR)**

Um pacote de skills para agentes de código com dois verificadores equivalentes em **Python (sem dependências externas)** e **Rust (binário único)** para remover cacoetes de IA, calques do inglês e vazamentos regionais em **9 idiomas**:

`en` · `ko` · `ja` · `zh-Hans` · `zh-Hant` · `es` · `de` · `fr` · `pt-BR`

Funciona no **Claude Code**, **Codex**, **Antigravity CLI** e **Cursor**. Nasceu durante a revisão do site em 9 idiomas e de 117 posts técnicos localizados do [Yardlet](https://github.com/zzunkie/yardlet), e foi refinado com pesquisas em comunidades nativas sobre padrões de escrita de IA em cada idioma.

## Como funciona

A ferramenta não sai substituindo palavras no escuro nem trava a escrita por padrão. Ela executa um ciclo de revisão em três passos:

1. **Varredura inicial (`scan`)**: o verificador em Python ou Rust lê o arquivo (pulando blocos de código e código inline) e aponta alertas `warn` (clichês de IA de alta confiança, calques do inglês, termos de português europeu em textos PT-BR) e avisos `info` (sinais de estilo ligados ao contexto, como gerundismo no fim da frase) com o número exato da linha. Nenhum arquivo é alterado nessa etapa.
2. **Reescrita pelo agente**: seu agente de código lê o guia correspondente em [`rules/pt-BR.md`](../../rules/pt-BR.md) (ou no idioma desejado) junto com o relatório do scan e reescreve o texto com o vocabulário natural de desenvolvedores no Brasil.
3. **Nova varredura e checagem de fidelidade (`scan` + `fidelity`)**: rodar `scan` de novo confirma que os alertas sumiram, e `fidelity <original> <rewritten>` confere se números, URLs, notas de rodapé, blocos de código, campos YAML `slug`/`date`, chaves JSON e placeholders `{n}` permaneceram intactos. Os dois comandos retornam código `1` quando há violação, prontos para rodar em CI ou hooks de pre-commit.

## Exemplos em português do Brasil

Cada exemplo abaixo preserva exatamente os mesmos fatos, o mesmo escopo e os mesmos números (`fidelity` PASS) enquanto remove clichês de IA, calques do inglês e termos de português europeu.

### 1. Texto de produto e interface (`copia-ui.md`)

Antes:

```text
Vale ressaltar que o app oferece uma experiência fluida para que o utilizador possa aceder aos ficheiros do projeto e rodar vários CLIs no mesmo ecrã, sem hooks nem mudanças na configuração.
```

O que o verificador aponta:

```text
$ humanize-check scan --lang pt-BR copia-ui.md
copia-ui.md:1 [pt-BR/PT-01/warn] 'Vale ressaltar' -> Expressão batida de IA em português.
copia-ui.md:1 [pt-BR/PT-01/warn] 'experiência fluida' -> Expressão batida de IA em português.
copia-ui.md:1 [pt-BR/PT-05/warn] 'utilizador' -> Vazamento de português europeu (PT-PT); em PT-BR use arquivo, usuário, tela, celular, acessar.
copia-ui.md:1 [pt-BR/PT-05/warn] 'aceder' -> Vazamento de português europeu (PT-PT); em PT-BR use arquivo, usuário, tela, celular, acessar.
copia-ui.md:1 [pt-BR/PT-05/warn] 'ficheiros' -> Vazamento de português europeu (PT-PT); em PT-BR use arquivo, usuário, tela, celular, acessar.
copia-ui.md:1 [pt-BR/PT-05/warn] 'ecrã' -> Vazamento de português europeu (PT-PT); em PT-BR use arquivo, usuário, tela, celular, acessar.
Summary: 6 warn, 0 info across 1 file(s).
```

Depois de reescrever com [`rules/pt-BR.md`](../../rules/pt-BR.md):

```text
O app deixa o usuário acessar os arquivos do projeto e rodar vários CLIs na mesma tela, sem hooks nem mudanças na configuração.
```

Por que mudou: trocamos os termos de português europeu (`utilizador` → `usuário`, `aceder` → `acessar`, `ficheiros` → `arquivos`, `ecrã` → `tela`) e cortamos o enchimento de IA (`Vale ressaltar`, `experiência fluida`).

### 2. Parágrafo de blog técnico (`post-blog.md`)

Antes:

```text
No cenário atual, uma alta taxa de acertos no cache desempenha um papel crucial para manter o custo de tokens sob controle.
Porém, ao olhar 8 dias de sessões, fica evidente que não se trata apenas de contar acertos, mas sim de medir o peso de cada falha: as leituras de cache somaram 98% dos tokens, mas apenas 52% do custo total.
Sempre que ocorre um miss, o sistema precisa gravar de novo no cache, e essa escrita custa muito mais caro do que ler.
Em conclusão, são as escritas de cache nas falhas que puxam o resto da conta.
```

O que o verificador aponta:

```text
$ humanize-check scan --lang pt-BR post-blog.md
post-blog.md:1 [pt-BR/PT-04/warn] 'No cenário atual' -> Abertura clichê ou metáfora inflada de IA.
post-blog.md:1 [pt-BR/PT-04/warn] 'desempenha um papel crucial' -> Abertura clichê ou metáfora inflada de IA.
post-blog.md:2 [pt-BR/PT-06/warn] 'não se trata apenas de contar acertos, mas sim de' -> Contraste artificial ou introdução/fechamento mecânico de IA.
post-blog.md:4 [pt-BR/PT-06/warn] 'Em conclusão' -> Contraste artificial ou introdução/fechamento mecânico de IA.
Summary: 4 warn, 0 info across 1 file(s).
```

Depois de reescrever com [`rules/pt-BR.md`](../../rules/pt-BR.md) (mesma linha em três frases, mesmos números):

```text
Uma taxa alta de acertos no cache costuma sugerir gasto baixo com tokens, mas 8 dias de sessões mostraram outro quadro.
As leituras de cache responderam por 98% dos tokens, porém só por 52% do custo total.
Cada miss exige uma escrita de cache bem mais cara do que ler, e são essas gravações que puxam o resto da conta.
```

Por que mudou: removemos a abertura genérica (`No cenário atual`, `desempenha um papel crucial`), o contraste artificial (`não se trata apenas de ... mas sim de`) e o fechamento mecânico (`Em conclusão`), preservando as três frases, a explicação e os números exatos (`8`, `98%`, `52%`).

Verificação após a edição:

```text
$ humanize-check scan --lang pt-BR --strict post-blog-final.md
PASS: 0 findings across 1 file(s).

$ humanize-check fidelity post-blog.md post-blog-final.md
PASS: fidelity invariants preserved.
```

## O que vem no repositório

- [`SKILL.md`](../../SKILL.md): regras compartilhadas de edição (nada de inventar números; preserva blocos de código, front matter Markdown, URLs, notas de rodapé e chaves JSON) e roteamento por idioma.
- [`rules/patterns.json`](../../rules/patterns.json): fonte única com **59 regras regex** (3 comuns e 56 específicas para os 9 idiomas), usada igualmente pelo Python e pelo Rust.
- [`rules/<lang>.md`](../../rules/pt-BR.md): guias de estilo para cada um dos 9 idiomas cobrindo clichês de IA, traduções literais do inglês, diferenças regionais (`zh-Hant` Taiwan vs. `zh-Hans`, `pt-BR` vs. português europeu) e exemplos de antes e depois.
- [`scripts/check_humanize.py`](../../scripts/check_humanize.py): CLI em Python 3 usando apenas a biblioteca padrão, pronto para rodar localmente sem instalar pacotes.
- [`cli/`](../../cli/) (`humanize-check`): CLI autônomo em Rust (`regex`, `serde`, `serde_json`) que embute `rules/patterns.json` na compilação e mantém paridade de saída com o script Python (validada em CI).
- [`install.sh`](../../install.sh): instala o skill em `~/.agents/skills/humanize-multilingual` e cria symlinks nas pastas de agentes encontradas (`--uninstall` remove tudo de forma limpa).

## Início rápido

### 1. Instalar o skill para agentes (funciona direto com Python 3)

```bash
git clone https://github.com/zzunkie/humanize-multilingual.git
cd humanize-multilingual
./install.sh
```

Depois peça ao seu agente para revisar um arquivo ou diretório usando o skill `humanize-multilingual`, ou rode o verificador Python direto no terminal:

```bash
# Escanear um arquivo ou pasta (detecta o idioma pelo caminho ou escrita)
python3 scripts/check_humanize.py scan path/to/posts/

# Escanear um idioma específico com saída JSON
python3 scripts/check_humanize.py scan --lang pt-BR --json i18n/pt-BR.json

# Conferir se a edição preservou todos os invariantes
python3 scripts/check_humanize.py fidelity original.md rewritten.md
```

### 2. Opcional: instalar o CLI autônomo em Rust (`humanize-check`)

Se você quiser um binário nativo único para pipelines de CI, hooks de pre-commit ou repositórios grandes com vários idiomas:

```bash
cargo install --path cli
```

O binário usa as mesmas flags e o mesmo formato JSON do script Python e já embute `rules/patterns.json` para rodar de qualquer pasta (substituível com `--patterns caminho/custom.json`):

```bash
humanize-check scan path/to/posts/
humanize-check scan --lang pt-BR --strict docs/pt-BR/
humanize-check fidelity original.md rewritten.md
```

## Idiomas suportados

O arquivo [`rules/patterns.json`](../../rules/patterns.json) reúne **59 regras**: **3 regras comuns** (`COMMON-01` a `COMMON-03`) e **56 regras específicas** distribuídas nos 9 idiomas.

| Idioma | Código | README traduzido | Guia de regras | Regras (`patterns.json`) | Foco principal |
| --- | --- | --- | --- | --- | --- |
| Inglês | `en` | [README.md](../../README.md) | [rules/en.md](../../rules/en.md) | 7 | Verbos inflados, rodeios de cópula, marcadores de discurso 2025-2026, autoridade vaga, caudas participiais |
| Coreano | `ko` | [한국어](README.ko.md) | [rules/ko.md](../../rules/ko.md) | 9 | Calques `~에 있어서`, sujeitos inanimados, passiva dupla, aberturas de apostila, fórmulas de contraste |
| Japonês | `ja` | [日本語](README.ja.md) | [rules/ja.md](../../rules/ja.md) | 7 | Finais evasivos (`ではないでしょうか`), calques `静かに無視`, `〜することができます`, excesso de `あなた` |
| Chinês simplificado | `zh-Hans` | [简体中文](README.zh-Hans.md) | [rules/zh-Hans.md](../../rules/zh-Hans.md) | 6 | `不是……而是……`, aberturas de falsa franqueza, jargões vazios (`底层逻辑`/`抓手`), `进行+verbo`, `在当地` |
| Chinês tradicional (Taiwan) | `zh-Hant` | [繁體中文](README.zh-Hant.md) | [rules/zh-Hant.md](../../rules/zh-Hant.md) | 4 | Muletas de IA e 29 filtros terminológicos China continental para Taiwan (`代碼`→`程式碼`, `緩存`→`快取`) |
| Espanhol | `es` | [Español](README.es.md) | [rules/es.md](../../rules/es.md) | 6 | Calques do inglês (`CLIs`, `sumérgete`, `desbloquear potencial`), falsas dicotomias, gerúndios de posterioridade |
| Alemão | `de` | [Deutsch](README.de.md) | [rules/de.md](../../rules/de.md) | 5 | `nahtlos`/`Wandteppich`/`facettenreich`, aberturas genéricas, nominalização pesada |
| Francês | `fr` | [Français](README.fr.md) | [rules/fr.md](../../rules/fr.md) | 6 | `faire du sens`, `adresser un problème`, `pierre angulaire`, enchimento de dissertação, contrastes binários |
| Português do Brasil | `pt-BR` | [Português (BR)](README.pt-BR.md) | [rules/pt-BR.md](../../rules/pt-BR.md) | 6 | `divisor de águas`/`mergulhar`, vazamentos PT-PT (`ficheiro`/`utilizador`/`ecrã`), gerundismo final |

## Testes

```bash
cargo test --manifest-path cli/Cargo.toml
cargo build --manifest-path cli/Cargo.toml
python3 -m unittest discover -s tests -v
```

`tests/test_checker.py` roda os testes unitários em Python e a checagem de paridade entre Python e Rust sempre que `cli/target/debug/humanize-check` estiver compilado.

## Créditos e licença

Todos os arquivos de regras, scripts, código Rust e testes deste repositório foram escritos do zero. Veja [CREDITS.md](../../CREDITS.md) para consultar os projetos open source monolíngues e discussões de comunidades nativas que orientaram este pacote.

Distribuído sob a [Licença MIT](../../LICENSE).
