"""Lexical first pass for AI-writing signs in English and Portuguese text.

Usage: python3 scan_text.py <file>   (or pipe text through stdin)

Prints every match with its line number, grouped by pattern ID from
references/patterns.md. It only finds surface wording: structural signs
(superficial analysis, vague attribution, rule of three) still need reading.
"""

import re
import sys
from dataclasses import dataclass
from pathlib import Path

SNIPPET_RADIUS = 40
WORDS_PER_THOUSAND = 1000


@dataclass(frozen=True)
class LexicalPattern:
    pattern_id: str
    label: str
    regex: re.Pattern[str]


def build(pattern_id: str, label: str, terms: list[str]) -> LexicalPattern:
    alternatives = "|".join(terms)
    return LexicalPattern(pattern_id, label, re.compile(rf"(?<!\w)(?:{alternatives})(?!\w)", re.IGNORECASE))


LEXICAL_PATTERNS = [
    build("C1", "importância/legado inflado", [
        r"stands as", r"serves as a (?:testament|reminder)", r"is a testament", r"a testament to",
        r"(?:crucial|pivotal|vital|significant|key) (?:role|moment)", r"reflects? broader",
        r"setting the stage", r"indelible mark", r"deeply rooted", r"evolving landscape", r"focal point",
        r"key turning point", r"marks? a shift",
        r"(?:desempenha|desempenhou|exerce) um papel (?:crucial|fundamental|vital|central|importante|essencial)",
        r"(?:é|são) um testemunho", r"serve como lembrete", r"marca indelével", r"profundamente enraizad[oa]s?",
        r"ponto de virada", r"abr(?:e|iu|indo) caminho para", r"cenário em constante evolução",
        r"tendências mais amplas", r"legado duradouro",
    ]),
    build("C1a", "moldou discussões/debates", [
        r"shaped (?:the )?(?:conversations?|discussions?|debates?)", r"prompted broader reflection",
        r"sparked (?:a )?debate", r"gerou (?:um )?debates?", r"moldou (?:as )?discussões",
        r"suscitou reflexões", r"discussões mais amplas",
    ]),
    build("C2", "notoriedade/cobertura de mídia", [
        r"independent coverage", r"(?:local|regional|national) media outlets", r"trade publications",
        r"(?:featured|profiled) in", r"ampla cobertura", r"mídia nacional e regional",
        r"veículos (?:especializados|de imprensa)", r"foi destaque em",
    ]),
    build("C2a", "identificação por fontes primárias", [
        r"(?:records|databases|listings|filings) (?:identify|list|describe)", r"personal website identifies",
        r"professional profile lists", r"site (?:oficial|pessoal) o identifica", r"registros o descrevem",
    ]),
    build("C2b", "presença online", [
        r"(?:active|strong) (?:social media|digital|online) presence", r"presença (?:ativa|forte) nas redes",
        r"forte presença digital",
    ]),
    build("C3", "gerúndio de análise superficial", [
        r"(?<=, )(?:highlighting|underscoring|emphasizing|reflecting|symbolizing|showcasing|ensuring|fostering|cultivating|contributing to|enhancing|reinforcing)",
        r"(?<=, )(?:destacando|ressaltando|evidenciando|refletindo|simbolizando|contribuindo para|promovendo|fomentando|garantindo|reforçando|consolidando|sublinhando)",
        r"valuable insights", r"insights valiosos", r"resonates? with", r"ressoa com",
    ]),
    build("C4", "ligação vaga", [
        r"(?:is|was|became) associated with", r"in connection with", r"in association with",
        r"(?:está|esteve|ficou) associad[oa] (?:a|ao|à)", r"em conexão com", r"em associação com",
    ]),
    build("C5", "atribuição vaga", [
        r"experts (?:argue|say|note)", r"observers have", r"industry reports", r"some critics argue",
        r"especialistas (?:apontam|afirmam|destacam|argumentam)", r"observadores (?:destacam|apontam)",
        r"críticos argumentam", r"diversas fontes", r"analistas do setor",
    ]),
    build("C6", "fórmula de desafios/futuro", [
        r"despite (?:its|these|their)", r"faces (?:several )?challenges", r"future outlook",
        r"apesar (?:de seu|desses|dos)", r"enfrenta (?:diversos |vários )?desafios", r"perspectivas futuras",
        r"olhando para o futuro",
    ]),
    build("C7", "seção prêmios e reconhecimento", [r"awards and recognition", r"prêmios e reconhecimento"]),
    build("L1", "vocabulário de IA (EN)", [
        r"additionally", r"align(?:s|ed)? with", r"boasts", r"bolstered", r"crucial", r"deep dive", r"delve[sd]?",
        r"delving", r"enduring", r"enhanc(?:e|es|ed|ing)", r"foster(?:s|ed|ing)?", r"garner(?:s|ed)?",
        r"interplay", r"intricac(?:y|ies)", r"intricate", r"landscape", r"meticulous(?:ly)?", r"pivotal",
        r"robust", r"showcas(?:e|es|ed|ing)", r"tapestry", r"testament", r"underscor(?:e|es|ed|ing)",
        r"vibrant", r"leverag(?:e|es|ed|ing)", r"multifaceted", r"quietly", r"seamless(?:ly)?",
    ]),
    build("L1", "vocabulário de IA (PT)", [
        r"além disso", r"adicionalmente", r"vibrante", r"intrincad[oa]s?", r"meticulos[oa]s?",
        r"meticulosamente", r"tapeçaria", r"mergulh(?:ar|a|amos) (?:em|no|na|fundo)", r"aprofund(?:ar|a)-se",
        r"panorama", r"fomentar", r"fomenta", r"potencializ(?:ar|a|ando)", r"alavanc(?:ar|a|ando)",
        r"multifacetad[oa]s?", r"no cerne", r"jornada", r"ecossistema", r"robust[oa]s?", r"desbloque(?:ar|ia)",
        r"sublinha", r"ressalta", r"evidencia",
    ]),
    build("L2", "evita é/são/tem", [
        r"serves as", r"stands as", r"functions as", r"operates as", r"refers to",
        r"serve como", r"atua como", r"se destaca como", r"configura-se como", r"refere-se a",
        r"conta com", r"dispõe de",
    ]),
    build("L3", "paralelismo negativo", [
        r"not (?:only|just|merely) [^.]{1,80}? but", r"it(?:'s| is) not [^.]{1,60}?, it(?:'s| is)", r"rather than",
        r"não (?:apenas|só|somente) [^.]{1,80}? (?:mas|como)", r"não se trata de [^.]{1,60}? mas",
        r"mais do que [^.]{1,40}?, (?:é|são)", r"em vez de",
    ]),
    build("L4", "título genérico como nome próprio", [r"^[A-ZÀ-Ý][^.\n]{5,80} refers to", r"^[A-ZÀ-Ý][^.\n]{5,80} refere-se"]),
    build("U1", "conversa com o usuário", [
        r"i hope this helps", r"of course!", r"certainly!", r"you're absolutely right", r"would you like",
        r"let me know", r"is there anything else", r"here is a", r"wikipedia-style",
        r"espero que (?:isso )?ajude", r"claro!", r"com certeza!", r"você tem toda (?:a )?razão",
        r"quer que eu", r"posso ajudar", r"fique à vontade", r"me avise", r"aqui está (?:um|uma|o|a)",
    ]),
    build("U2", "ressalva sobre fontes/uso", [
        r"it(?:'s| is) (?:important|worth) (?:to note|noting)", r"specific details are (?:limited|scarce)",
        r"not widely (?:available|documented|disclosed)", r"based on (?:the )?available information",
        r"in the (?:provided|available) sources", r"does not by itself establish", r"should (?:be treated|be presented) as",
        r"should not be confused with",
        r"é importante (?:notar|ressaltar|destacar|lembrar)", r"vale (?:destacar|ressaltar|notar|lembrar)",
        r"cabe lembrar", r"informações específicas são (?:limitadas|escassas)", r"com base nas informações disponíveis",
        r"nas fontes disponíveis", r"por si só,? não (?:comprova|estabelece)", r"deve ser (?:tratad|entendid|lid)[oa] como",
        r"não deve ser confundid[oa]",
    ]),
    build("U3", "placeholder", [
        r"\[[A-ZÀ-Ýa-zà-ý' ]{2,40}\]", r"\d{4}-xx-xx", r"xx/xx/\d{4}", r"example\.com/\S*", r"\(add [^)]{1,40} here\)",
        r"\(adicione [^)]{1,40}\)", r"\(if available\)", r"\(se disponível\)",
    ]),
    build("H1", "tom promocional", [
        r"nestled", r"in the heart of", r"groundbreaking", r"renowned", r"diverse array", r"commitment to",
        r"natural beauty", r"encravad[oa]", r"aninhad[oa]", r"no coração d[eoa]", r"renomad[oa]s?",
        r"revolucionári[oa]s?", r"compromisso com", r"beleza natural", r"diversificada gama",
    ]),
    build("H2", "data de corte", [r"as of my last (?:knowledge )?update", r"até minha última atualização"]),
    build("H3", "resumo final", [
        r"in summary", r"in conclusion", r"overall,", r"em resumo", r"em suma", r"em síntese", r"de modo geral",
    ]),
    build("H4", "recusa do chatbot", [r"as an ai language model", r"como (?:um )?modelo de linguagem"]),
    build("M2", "código interno vazado", [r"contentReference\[oaicite:\d+\]", r"oai_citation", r"turn\d+search\d+"]),
    build("R6", "rastreamento de chatbot em URL", [
        r"utm_source=(?:chatgpt\.com|openai|copilot\.com)", r"referrer=grok\.com",
    ]),
]

EM_DASH = "—"
MARKDOWN_BOLD = re.compile(r"\*\*[^*\n]+\*\*")
EMOJI = re.compile(r"[\U0001F300-\U0001FAFF☀-➿]")
WORD = re.compile(r"\w+")


def read_input(arguments: list[str]) -> str:
    if len(arguments) > 1:
        return Path(arguments[1]).read_text(encoding="utf-8")
    if sys.stdin.isatty():
        raise SystemExit("Pass a file path or pipe text through stdin.")
    return sys.stdin.read()


def snippet(line: str, start: int, end: int) -> str:
    left = max(0, start - SNIPPET_RADIUS)
    right = min(len(line), end + SNIPPET_RADIUS)
    return line[left:right].strip()


def find_matches(lines: list[str]) -> dict[tuple[str, str], list[tuple[int, str]]]:
    matches: dict[tuple[str, str], list[tuple[int, str]]] = {}
    for line_number, line in enumerate(lines, start=1):
        for lexical_pattern in LEXICAL_PATTERNS:
            for found in lexical_pattern.regex.finditer(line):
                key = (lexical_pattern.pattern_id, lexical_pattern.label)
                matches.setdefault(key, []).append((line_number, snippet(line, found.start(), found.end())))
    return matches


def per_thousand(count: int, word_count: int) -> float:
    return round(count * WORDS_PER_THOUSAND / word_count, 1) if word_count else 0.0


def print_report(text: str) -> None:
    lines = text.splitlines()
    word_count = len(WORD.findall(text))
    matches = find_matches(lines)
    total_hits = sum(len(hits) for hits in matches.values())

    print(f"Palavras: {word_count} | ocorrências lexicais: {total_hits} ({per_thousand(total_hits, word_count)} por mil palavras)")
    print(f"Travessões: {text.count(EM_DASH)} | negrito Markdown: {len(MARKDOWN_BOLD.findall(text))} | emojis: {len(EMOJI.findall(text))}")
    print()
    for (pattern_id, label), hits in sorted(matches.items()):
        print(f"[{pattern_id}] {label}: {len(hits)}")
        for line_number, context in hits:
            print(f"    linha {line_number}: …{context}…")
    if not matches:
        print("Nenhuma ocorrência lexical. Isso não descarta IA: faça a leitura estrutural.")


if __name__ == "__main__":
    print_report(read_input(sys.argv))
