---
name: ai-writing-signs
description: Detecta e remove sinais de texto escrito por IA (ChatGPT, Claude, Gemini, Grok), em português e inglês, com base no guia "Signs of AI writing" da Wikipedia. Use sempre que o usuário quiser saber se um texto "parece IA" ou "foi feito pelo ChatGPT", pedir para revisar, humanizar, deixar mais natural ou "menos robótico" um texto, artigo, post, e-mail, redação, verbete ou resumo de edição, ou quando ele pedir para você escrever algo que não deve soar como IA. Também use ao revisar rascunhos de Wikipedia, textos com citações suspeitas, links com utm_source=chatgpt.com ou comentários colados de chatbot, mesmo que o usuário não fale em "IA" explicitamente.
---

# Sinais de escrita por IA

Esta skill faz três coisas: **analisa** um texto e aponta os sinais de IA, **reescreve** o texto sem esses vícios, e serve de **guia** quando você mesmo escreve algo do zero.

A base é o guia "Wikipedia:Signs of AI writing", mantido pelo WikiProject AI Cleanup. Ele parte de uma ideia simples: modelos de linguagem tendem à média estatística. Trocam fatos específicos e incomuns por frases genéricas e positivas que serviriam para qualquer assunto. Quase todos os padrões são variações disso: inflar importância, atribuir a "especialistas", comentar o fato em vez de dizer o fato.

## Arquivos de apoio

- `references/patterns.md`: catálogo completo com IDs (C1, L3, U2...), termos em inglês e equivalentes em português, força de cada sinal e como corrigir. Também traz sinais de escrita humana, indicadores que **não** funcionam e a linha do tempo do vocabulário por modelo. Leia sempre que for analisar ou reescrever.
- `references/wiki-markup-citations.md`: marcação, referências bibliográficas, comentários em discussões, resumos de edição e outros sinais de contexto Wikipedia. Leia só quando o texto tiver marcação, citações ou for um desses formatos.
- `scripts/scan_text.py`: varredura lexical rápida. Rode com `python3 scripts/scan_text.py <arquivo>` (ou passe o texto por stdin) para listar as ocorrências com número de linha. Ela só acha palavras e expressões; padrões estruturais (análise superficial, regra de três, atribuição vaga) dependem de leitura atenta.

## Princípios que valem para os três modos

**São observações, não provas.** Nenhum sinal isolado comprova uso de IA. O que conta é o acúmulo: vários sinais diferentes, de categorias diferentes, no mesmo texto. A própria Wikipedia avisa que acusações falsas afastam pessoas, que humanos erram muito ao julgar isso, e que detectores automáticos (GPTZero, Pangram) erram bastante. Por isso, fale em "sinais" e "probabilidade", nunca em "foi escrito por IA" como fato, a menos que haja um sinal inequívoco (ver abaixo).

**Alguns sinais são praticamente prova.** Conversa com o usuário colada no texto ("Claro! Aqui está..."), placeholders tipo `[Nome do artista]` ou `2025-XX-XX`, código interno vazado como `contentReference[oaicite:1]`, e `utm_source=chatgpt.com` nas URLs (este prova que uma IA achou a fonte, não necessariamente que escreveu o texto).

**Contexto e data importam.** Texto anterior a 30/11/2022 (lançamento do ChatGPT) não é de chatbot. O vocabulário muda com cada geração de modelo: "delve" e "tapestry" são de 2023–2024; "leverage", "quietly", "steady" e frases curtas são de 2026. As ressalvas do tipo "deve ser tratado como X e não como Y" só aparecem depois de julho de 2026. Use a linha do tempo de `patterns.md` para calibrar.

**Português exige cuidado extra.** Os termos em português do catálogo são adaptações por analogia, não medições. Algumas coisas que são sinal em inglês são normais em português: aspas curvas em texto publicado, travessão em diálogos e incisos, "além disso" em redação escolar. Pese esses sinais para baixo.

**Ignore os indicadores que não funcionam.** Gramática perfeita, tom formal, texto "sem graça", palavras de transição isoladas e falta de fontes não são evidência. A lista completa está na seção N de `patterns.md`.

## Modo 1: analisar

Use quando o usuário pergunta se um texto parece IA, ou pede uma revisão.

1. Se o texto for longo ou estiver em arquivo, rode `scripts/scan_text.py` para a varredura lexical inicial.
2. Leia o texto inteiro com o catálogo em mente, procurando os padrões estruturais que o script não pega: importância inflada (C1), gerúndio de análise no fim da frase (C3), ligação vaga (C4), atribuição vaga (C5), fórmula de desafios (C6), paralelismos negativos (L3), regra de três (L5), ressalvas sobre fontes (U2).
3. Procure também os sinais de escrita humana (seção S) e pese contra.
4. Monte o relatório no formato abaixo.

Formato do relatório:

```
## Avaliação geral
[Uma frase com o veredito calibrado: "nenhum sinal relevante", "poucos sinais, provavelmente humano",
"vários sinais moderados", "muitos sinais fortes" ou "sinal inequívoco de IA". Depois, em 2–3 frases,
o porquê: quais categorias apareceram e o que pesou a favor de autoria humana.]

## Sinais encontrados
### Nome do padrão em linguagem simples (força)
> "trecho exato do texto"
Por que é um sinal: [explicação curta e concreta, ligada a este trecho]

[repita para cada sinal; agrupe ocorrências repetidas do mesmo padrão num item só, citando 2–3 trechos]

## Sinais de escrita humana
[o que pesa a favor de humano, ou "nenhum relevante"]

## Ressalvas
[limites da análise: idioma, data desconhecida, texto curto, sinais que podem ter outra explicação]
```

Ordene os sinais do mais forte para o mais fraco. Cite sempre o trecho exato, porque o usuário precisa ver onde está o problema para concordar ou discordar. Ao final, ofereça reescrever, exceto quando o texto parece humano e reescrever só atrapalharia (por exemplo, uma redação escolar que o autor precisa defender).

Os IDs do catálogo (C1, L3b...) são para você se orientar, não para o usuário. Na resposta, chame cada padrão pelo nome em linguagem simples ("importância exagerada", "especialistas sem nome"). Só mostre os IDs se o usuário pedir ou estiver claramente trabalhando com o próprio guia da Wikipedia.

Mantenha a resposta proporcional ao texto analisado: um parágrafo curto não precisa de onze seções. Agrupe sinais fracos numa linha só quando eles não mudam o veredito.

## Modo 2: reescrever

Use quando o usuário pede para humanizar, naturalizar ou "tirar a cara de IA" de um texto, ou aceita a oferta depois da análise.

O objetivo é um texto que diga mais com menos, não um texto disfarçado. Na prática:

- **Troque comentário por fato.** "Desempenha um papel crucial na economia local" vira o fato que sustenta isso ("emprega 300 pessoas", "responde por 12% do ICMS"), se ele estiver no texto. Se não estiver, corte a frase. **Nunca invente dados, fontes, nomes ou números** para preencher o lugar do que foi cortado; se faltar informação, avise o usuário em vez de criar.
- **Nomeie quem disse.** "Especialistas apontam" vira "Segundo fulano" se a fonte existir no texto; senão, corte ou marque para o usuário.
- **Volte ao verbo simples.** "Serve como sede" vira "é a sede"; "conta com três salas" vira "tem três salas".
- **Afirme direto.** "Não apenas X, mas também Y" vira uma frase sobre Y (e X, se X importar).
- **Quebre a regra de três** quando o terceiro item for enchimento.
- **Apague conversa com o usuário, ressalvas sobre fontes e resumos finais** ("Em suma...").
- **Corrija a formatação**: títulos só com a primeira palavra em maiúscula, sem negrito no meio do texto, sem emojis em títulos, lista só quando o conteúdo é de fato uma lista.

Cuidado com a correção exagerada, que vira outro sinal:

- Não troque uma palavra inflada por um sinônimo igualmente inflado ("crucial" por "fundamental").
- Não elimine toda pontuação "rica" e deixe só vírgula e ponto em frases do mesmo tamanho; modelos de 2026 fazem exatamente isso. Varie o tamanho das frases e use dois-pontos, parênteses ou travessão quando o conteúdo pedir.
- Não fuja de repetir uma palavra quando a repetição é natural (variação elegante é sinal H8).
- Preserve o idioma, o registro e o propósito do original. Um post de LinkedIn continua post de LinkedIn.

Entregue nesta ordem: o texto reescrito completo; depois uma lista curta das principais mudanças, cada uma com o nome do padrão em linguagem simples e o antes/depois; por fim, qualquer lacuna em que você precisou cortar algo por falta de fato concreto, para o usuário decidir se quer completar.

## Modo 3: escrever do zero

Quando o usuário pede um texto que não deve soar como IA, ou quando ele aciona esta skill antes de pedir um texto, escreva seguindo o modo 2 desde o início: fatos concretos em vez de importância genérica, verbos simples, atribuição nominal, sem paralelismos negativos, sem resumo final, sem fórmula de "desafios e perspectivas". Depois de escrever, releia o resultado contra o catálogo e corrija o que escapou antes de entregar. Não é preciso mostrar essa autoverificação ao usuário, a menos que ele peça.
