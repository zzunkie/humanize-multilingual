# Português do Brasil (`pt-BR`) — Regras de revisão

Elimine calques do inglês, vazamentos de português europeu e cacoetes de IA para deixar o texto natural, direto e com o vocabulário real de desenvolvedores no Brasil.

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
4. **Capitalização e pontuação:** Usar caixa de frase nos títulos (evitar Title Case do inglês). Remover travessões longos (`—`) usados como muleta; preferir vírgulas, parênteses ou ponto final. Usar aspas retas (`"`) em JSON/UI.
5. **Vazamento de PT-PT, clichês corporativos e abertura enrolada:** Trocar termos europeus (*ficheiro* → `arquivo`, *utilizador* → `usuário`, *ecrã* → `tela`, *telemóvel* → `celular`, *aceder* → `acessar`) e calques como *endereçar um problema* (→ `resolver o problema`). Cortar *no cenário atual*, *mergulhar fundo*, *divisor de águas*, *peça-chave*, *não se trata apenas de X, mas sim de Y*, emojis decorativos em listas (`🚀` `💡`) e fechamentos genéricos (*Em conclusão*, *Portanto, fica claro que*).

## Exemplo

- **Antes:** «Vale ressaltar que esta ferramenta robusta possui suporte abrangente para múltiplos CLIs, garantindo uma experiência fluida.»
- **Depois:** «Roda vários CLIs lado a lado na mesma janela, sem wrappers e sem alterar a configuração de nenhum deles.»
