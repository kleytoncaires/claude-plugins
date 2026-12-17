# Sinais em marcação, citações, comentários e resumos de edição

Leia este arquivo quando o texto analisado tiver marcação (wikitexto, Markdown, HTML), referências bibliográficas, ou for um comentário em discussão, resumo de edição, rascunho de Wikipedia ou página de perfil. Fonte: "Wikipedia:Signs of AI writing", novembro de 2026.

## Sumário

- [M. Marcação](#m-marcação)
- [R. Citações e referências](#r-citações-e-referências)
- [D. Comentários em discussões](#d-comentários-em-discussões)
- [RS. Resumos de edição](#rs-resumos-de-edição)
- [W. Outros sinais de contexto Wikipedia](#w-outros-sinais-de-contexto-wikipedia)

---

## M. Marcação

- **M1. Markdown onde ele não funciona** — força: forte. `**negrito**`, `#` para títulos, `---` ou `----` como divisória, links `[texto](url)` em vez de `[[wikilink]]` ou `[url texto]`.
- **M2. Código interno do chatbot vazado** — força: inequívoca. Cada chatbot tem o seu; o ChatGPT às vezes deixa `contentReference[oaicite:1]`, `oai_citation`, `turn0search0` e semelhantes.
- **M3. Categorias inexistentes e predefinições (templates) que não existem** — força: moderada.

## R. Citações e referências

- **R1. Links externos quebrados** — força: forte quando vários links de um texto novo estão quebrados (site inexistente, 404). Cuidado com links que só abrem para quem tem acesso (biblioteca universitária) ou que foram alterados por robôs.
- **R2. DOI ou ISBN inválido** — força: forte. ISBN tem dígito verificador; se a conta não fecha, o número está errado.
- **R3. DOI válido que leva a outro artigo** — força: forte. Referência inventada que usa um DOI real de um artigo sem relação. Exemplo da página: dois artigos atribuídos a "Proceedings of the IEEE" que não existem, um deles assinado por um autor morto havia mais de 30 anos.
- **R4. Livro citado sem página nem URL**, ou com página que não confirma o texto — força: moderada. Desconfie de livro de tema geral ou muito citado associado a uma afirmação específica.
- **R5. Uso errado ou fora do padrão de referências** — força: moderada. Reaproveitamento de referência com sintaxe errada depois de cada frase; links como `pubmed.ncbi.nlm.nih.gov/3` (IDs baixíssimos, sequenciais); símbolo `↩` nas notas de rodapé.
- **R6. Parâmetros de rastreamento de chatbot nas URLs** — força: forte para "uma IA achou essa fonte", mas não prova que a IA escreveu o texto.
  - `utm_source=chatgpt.com`, `utm_source=openai` (ChatGPT)
  - `utm_source=copilot.com` (Microsoft Copilot)
  - `referrer=grok.com` (Grok)
- **R7. Referências declaradas na lista final mas nunca usadas no texto** — força: moderada. Na Wikipedia gera o erro "A list-defined reference named ... is not used in the content".
- **R8. Placeholders em citações** — ver U3 em `patterns.md` (`access-date=2025-XX-XX`, `url=URL`, `example.com/source1`).

## D. Comentários em discussões

Quem cola resposta de IA em discussões costuma:

- **D1.** Citar políticas e diretrizes de forma errada, ou inventar atalhos que não levam a lugar nenhum (às vezes só "WP").
- **D2.** Inserir faixas/avisos de manutenção sempre que fala deles.
- **D3.** Escrever comentários longos divididos em seções com título (Markdown, texto ou subtítulos).
- **D4.** Minimizar o uso de IA dizendo que "revisou pessoalmente" ou que o texto "reflete suas ideias".
- **D5.** Pedir aos críticos que digam exatamente o que precisa melhorar.
- **D6.** Dizer que a suspeita é "especulação sem provas concretas".
- **D7.** Pedir que foquem em melhorar o conteúdo em vez de discutir se foi feito por IA.
- **D8.** Soar como atendente: "revisei cuidadosamente", "peço desculpas pelo transtorno", "agradeço a compreensão".

## RS. Resumos de edição

Os resumos de edição de IA seguem fórmulas rígidas, raras antes de 2023. Quanto mais o resumo foge da fórmula, menos provável que seja IA. Abreviações como "ce" (copy edit) indicam humano.

- **RS1. Fórmula geral.** Às vezes com o preâmbulo do chatbot ("ChatGPT: Revisei o conteúdo para..."). Resumos antigos vêm em primeira pessoa com vocabulário de IA.
- **RS2. Garantia genérica de que segue as regras.** EN: ensured that... adheres to, refined, enhanced, enriched, streamlined, improved, in compliance with, Wikipedia guidelines/style/standards, revised, verifiability, neutrality, neutral tone, encyclopedic tone, clarity, flow. PT: garanti conformidade com as diretrizes, aprimorei, enriqueci, otimizei, melhorei a neutralidade, a verificabilidade, a clareza e a fluidez, tom enciclopédico. Quanto mais garantias juntas, e de tipos diferentes, mais forte o sinal.
- **RS3. Dizer o que foi preservado ou evitado.** EN: preserved/preserving, retained/retaining, avoided/avoiding, ensured/ensuring, aimed/aiming to. PT: preservei, mantive, evitei, assegurei, buscando. Humanos raramente descrevem o que não mexeram.
- **RS4. Ênfase em ter fontes, sem dizer qual informação entrou.** EN: added sourced/verified information/content/section, added coverage/citations/references, improved attribution, with independent/secondary sources. PT: adicionei conteúdo com fontes, adicionei informações verificadas, melhorei a atribuição, com fontes independentes.
- **RS5. Nomes de parâmetros e marcação técnica** citados com a sintaxe original (`image_size`, colchetes, sinais de igual).
- **RS6. Mencionar a revisão** ("abordei o feedback do revisor"), algo óbvio que um humano não escreveria.

## W. Outros sinais de contexto Wikipedia

- **W1. Mudança brusca no estilo** da mesma pessoa (gramática impecável no artigo e errada nas discussões, ou mudança de variante do idioma).
- **W2. "Declaração de submissão"** no rascunho, explicando ao revisor por que o artigo deve ser aceito ou declarando uso de IA.
- **W3. Avisos de manutenção já colocados** no rascunho (aviso de "recusado" sem justificativa, proteção que não faz sentido).
- **W4. Página de perfil em formato pronto**: "Bem-vindo à minha página!", "Sobre mim", "Meus interesses", "Vamos nos conectar", listas com título em negrito.
- **W5. Burlar permissões**: muitas edições inofensivas e rápidas em temas variados para inflar a contagem. Só use num sentido: muita edição de IA não é automaticamente isso.
- **W6. Vieses no conteúdo**: herdados do treino (ex.: visão centrada no Ocidente).
