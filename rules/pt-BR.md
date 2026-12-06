# Português do Brasil (`pt-BR`): Regras de revisão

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
4. **Capitalização e pontuação:** Usar caixa de frase nos títulos (evitar Title Case do inglês). Remover travessões longos (U+2014) usados como muleta; preferir vírgulas, parênteses ou ponto final. Usar aspas retas (`"`) em JSON/UI.
5. **Vazamento de PT-PT, clichês corporativos e abertura enrolada:** Trocar termos europeus (*ficheiro* → `arquivo`, *utilizador* → `usuário`, *ecrã* → `tela`, *telemóvel* → `celular`, *aceder* → `acessar`) e calques como *endereçar um problema* (→ `resolver o problema`). Cortar *no cenário atual*, *mergulhar fundo*, *divisor de águas*, *peça-chave*, *não se trata apenas de X, mas sim de Y*, emojis decorativos em listas (`🚀` `💡`) e fechamentos genéricos (*Em conclusão*, *Portanto, fica claro que*).
6. **Calques verbais e metáforas literais do inglês:** Não traduzir ao pé da letra verbos e expressões de produto do inglês (*translate*, *land*, *root cause*, *ceiling*, *end-to-end*) quando já existe um jeito natural de dizer em português.
   - Ex.: `traduzir um PRD em telas` → `desdobrar um PRD em telas` ou `definir as telas a partir do PRD`; `aterrissagem` (de *landing*) → `entrada` ou `acesso`; `causa raiz` (quando vira bordão repetido) → `causa principal` ou `origem do problema`; `teto` (de *ceiling*) → `estagnação` ou `limite`; `medição ponta a ponta` → `medição da entrada até a compra`.
7. **Excesso de verbos físicos de impacto:** Uma metáfora física isolada (*close*, *lock*, *cut*, *lay down*, *absorb*, *rip up*) até dá ritmo, mas empilhar quatro ou cinco no mesmo documento denuncia texto de IA na hora. Trocar por verbos diretos do dia a dia.
   - Ex.: `fechamos como falha` → `encerramos` ou `descartamos`; `travamos os critérios` → `definimos os critérios`; `cortamos 3 itens` → `tiramos 3 itens` ou `excluímos 3 itens`; `lançamos as bases` → `preparamos a base`; `absorvido em` → `incorporado em`; `sem rasgar tudo` / `sem demolir` → `sem refazer tudo`.
8. **Sujeito inanimado e combinação forçada de ferramenta com resultado:** Evitar tratar banco de dados, documento ou ferramenta como agente direto de uma decisão humana.
   - Ex.: `confirmamos o resultado via banco de produção` → `conferimos o resultado nos dados reais de produção`; `3 PRDs se sobrepuseram` → `unificamos 3 especificações em um só fluxo`.
9. **Jargão empolado de auditoria ou tribunal:** Não misturar vocabulário jurídico, acadêmico ou de auditoria em documentos de trabalho, nem comentários autoelogiosos como "autodescartado". Usar a linguagem direta da equipe.
   - Ex.: `autodescartado` → `separado do efeito de tela` ou `excluído da conta`; `agregação incorreta` → `erro de contagem` ou `classificação errada`; `julgamento suspenso` → `ainda sem conclusão`; `no dia útil seguinte` → `no dia seguinte`.
10. **Notas internas de ressalva promovidas a títulos:** Não transformar anotações defensivas de bastidor ("Métricas que escolhemos não contar / julgamento suspenso", "Cuidado com a ilusão") em títulos de slide ou seção para encenar transparência. Separar com naturalidade o que já foi comprovado do que segue em teste.
11. **Clonagem de ritmo e layout entre slides ou seções:** Mesmo quando cada frase isolada passa na revisão, repetir o mesmo molde (`[Oração A], [Oração B] entregou X.`) em quinze slides seguidos, lotar o topo com quatro cartões grandes de KPI ou espalhar selos `01/02` em formato de pílula entrega o texto como modelo pronto de IA. Alternar títulos nominais (`Validação e encerramento`) com frases curtas (`Encontramos o gargalo no checkout.`) e manter cartões numéricos só para resultados reais.

## Exemplo

- **Antes:** «Vale ressaltar que esta ferramenta robusta possui suporte abrangente para múltiplos CLIs, garantindo uma experiência fluida.»
- **Depois:** «Roda vários CLIs lado a lado na mesma janela, sem wrappers e sem alterar a configuração de nenhum deles.»
