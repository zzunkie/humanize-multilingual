# Português do Brasil (`pt-BR`): Regras de revisão

Elimine calques do inglês, vazamentos de português europeu e cacoetes de IA para deixar o texto natural, direto e no português usado no dia a dia no Brasil.

## Cacoetes de IA e traduções literais

1. **Palavras e fórmulas batidas de IA:** Cortar ou substituir *perfeitamente*, *sem esforço*, *robusto*, *abrangente*, *crucial*, *fundamentalmente*, *vale ressaltar*, *além disso*, *portanto*, *em suma*, *eis o que...*, *não apenas X, mas também Y*.
2. **Calques do inglês e português europeu:**
   - *Composer* (UI) → `editor` ou `caixa de mensagem` (evitar `compositor`).
   - *Transcript* → `transcrição` (evitar `transcrito`).
   - *Trash* (macOS) → `Lixeira` (evitar `Lixo`).
   - *Streaming* → `em streaming` (evitar `transmitindo`).
   - *Wrapper / schema / stack* → manter os termos usados por devs no Brasil em vez de `invólucro`, `esquemas`, `pilha`.
   - Preferir `tem`/`têm` a `possui`/`possuem` quando o tom é direto.
3. **Gerundismo raso no fim da frase:** Evitar caudas como `..., garantindo que...`, `..., permitindo mostrar...`, `..., confirmando que...`. Dividir em duas frases curtas.
4. **Capitalização e pontuação:** Usar caixa de frase nos títulos (evitar Title Case do inglês). Remover travessões longos (U+2014) usados como muleta; preferir vírgulas, parênteses ou ponto final. Usar aspas retas (`"`) em JSON/UI.
5. **Vazamento de PT-PT, clichês corporativos e abertura enrolada:** Trocar termos europeus (*ficheiro* → `arquivo`, *utilizador* → `usuário`, *ecrã* → `tela`, *telemóvel* → `celular`, *aceder* → `acessar`) e calques como *endereçar um problema* (→ `resolver o problema`). Cortar *no cenário atual*, *mergulhar fundo*, *divisor de águas*, *peça-chave*, *não se trata apenas de X, mas sim de Y*, emojis decorativos em listas (`🚀` `💡`) e fechamentos genéricos (*Em conclusão*, *Portanto, fica claro que*).
6. **Calques verbais e metáforas literais do inglês:** Não traduzir ao pé da letra expressões do inglês (*reduce friction*, *leverage*, *root cause*, *hit a ceiling*, *end-to-end*) quando já existe um jeito natural de dizer em português.
   - Ex.: `reduzir o atrito` → `simplificar o fluxo` ou `tirar etapas`; `alavancar` → `aproveitar`; `causa raiz` (quando vira bordão repetido) → `causa principal` ou `origem do problema`; `bater no teto` → `estagnar` ou `chegar ao limite`; `medição ponta a ponta` → `medição do processo completo`.
7. **Excesso de metáforas físicas de impacto:** Uma metáfora isolada (`lançar as bases para`, `mover o ponteiro`, `dobrar a aposta`) até dá ritmo, mas empilhar várias no mesmo documento denuncia texto de IA na hora. Trocar por verbos diretos (`preparar`, `melhorar`, `focar`, `substituir`).
8. **Sujeito inanimado e combinação forçada de ferramenta com resultado:** Evitar tratar banco de dados, documento ou ferramenta como agente direto de uma decisão humana.
   - Ex.: `o banco de dados confirmou nossa hipótese` → `conferimos a hipótese nos dados reais de produção`; `3 especificações se sobrepuseram` → `unificamos 3 especificações em um só fluxo`.
9. **Jargão empolado de parecer ou auditoria:** Não misturar vocabulário acadêmico ou de parecer jurídico em documentos de trabalho.
   - Ex.: `merece uma avaliação mais aprofundada` → `precisa de mais revisão`; `indica uma correlação significativa` → `mostra uma relação clara`; `no dia útil seguinte` (quando basta o dia seguinte) → `no dia seguinte`.
10. **Notas internas de ressalva promovidas a títulos:** Não transformar anotações defensivas ("Limitações e ressalvas", "O que estes dados não comprovam") em títulos grandes de slide ou seção para encenar transparência. Separar com naturalidade o que já foi comprovado do que segue em teste.
11. **Clonagem de ritmo e layout entre slides ou seções:** Mesmo quando cada frase isolada passa na revisão, repetir o mesmo molde de título em todos os slides, lotar o topo com quatro cartões grandes de KPI ou espalhar selos `01/02` em formato de pílula entrega o texto como modelo pronto de IA. Alternar títulos nominais com frases curtas e manter cartões numéricos só para resultados reais.

## Exemplo

- **Antes:** «Vale ressaltar que esta ferramenta robusta possui suporte abrangente para múltiplos bancos de dados, garantindo uma experiência fluida.»
- **Depois:** «Conecta vários bancos de dados no mesmo painel, sem plugins extras e sem alterar a configuração atual.»
