---
name: project-patterns-review
description: "Revisão de padrões do projeto: analisa as mudanças da branch atual (vs develop/main) e verifica se seguem a organização, arquitetura, nomenclatura e convenções JÁ usadas no próprio repositório, citando sempre o código de referência. Use quando pedirem para checar se as mudanças seguem os padrões do projeto, a organização de pastas, a arquitetura ou as convenções. Para caçar bugs em geral, use pr-code-review."
---

# Revisão de padrões do projeto

## Objetivo
Analisar as mudanças propostas na branch atual e verificar se seguem os padrões de organização, arquitetura e estilo **que este projeto já adota**. O foco não é boas práticas em geral: é a consistência com o código que já existe. Esta tarefa é só de análise; não altere nenhum arquivo de código.

## Passo 1: Entender as mudanças
1. Descubra a branch base: use `develop`; se não existir, `main`; se o usuário indicar outra, use a dele.
2. Calcule o merge-base:
   ```bash
   git merge-base HEAD develop
   ```
3. Liste os arquivos alterados, criados, removidos e renomeados:
   ```bash
   git diff --name-status <merge-base>...HEAD
   ```
4. Leia o diff completo (`git diff <merge-base>...HEAD`) e também o que ainda não foi commitado (`git status`, `git diff`, `git diff --staged`).
5. Resuma em 3 a 5 linhas o que a mudança faz e qual parece ser a intenção.

Se não houver nenhuma mudança, diga isso e pare.

## Passo 2: Levantar os padrões do projeto (antes de julgar)
Não presuma nenhum padrão. Extraia-os do próprio repositório:
- **Documentação:** CLAUDE.md, README, CONTRIBUTING, `docs/`, ADRs, se existirem.
- **Configuração:** ESLint, Prettier, tsconfig (paths e aliases), EditorConfig, regras de lint customizadas.
- **Estrutura de pastas:** como o projeto organiza o código (por feature, por camada, por domínio, módulos, `components/`, `hooks/`, `services/`, `utils/` etc.).
- **Código vizinho:** para cada arquivo alterado, abra 2 ou 3 arquivos *irmãos* (mesma pasta ou mesmo tipo) e use-os como referência do padrão local.

Registre cada padrão encontrado com um exemplo real (`arquivo:linha`) que o comprove.

## Passo 3: Verificar a aderência
Compare cada arquivo alterado com os padrões levantados.

**Organização e arquitetura**
- O arquivo está na pasta/camada certa? Foi criado algo novo onde já existe um lugar para isso?
- As responsabilidades estão separadas como no restante do projeto (UI × lógica × acesso a dados × tipos)?
- Há imports que quebram a direção das dependências (domínio importando UI, um módulo acessando o interno de outro)?
- O que já existe foi reaproveitado (componentes, hooks, utils, services, constantes)? Aponte duplicações com o caminho do código já existente.

**Nomenclatura e convenções**
- Nomes de arquivos e pastas (kebab-case, PascalCase, sufixos como `.service.ts`, `.types.ts`, `.test.ts`).
- Nomes de funções, variáveis, componentes, tipos e constantes.
- Padrão de exports (default × named), barrels (`index.ts`), uso de aliases de import em vez de caminhos relativos longos.

**Padrões de código**
- Tratamento de erros, logging, validação de entrada e chamadas de API feitos como no restante do projeto.
- Gerenciamento de estado, tipagem (evitar `any` se o projeto evita), enums/constantes em vez de valores mágicos.
- Estilo de componentes, estilização e acessibilidade, se for front-end.

**Testes e qualidade**
- Existem testes no mesmo padrão e local dos testes existentes? O que ficou sem cobertura?
- Código morto, `console.log`, TODOs soltos, arquivos esquecidos.

**Correção (só o que for evidente)**
- Bugs claros, casos de borda ignorados, problemas óbvios de segurança ou performance.

## Regras
- Toda crítica precisa citar o trecho alterado (`arquivo:linha`) **e** o padrão de referência no projeto (`arquivo:linha`). Sem essa evidência, não aponte.
- Se o próprio projeto for inconsistente em algo, diga isso em vez de tratar como erro da mudança.
- Não sugira refatorar código que não foi alterado, a não ser que a mudança dependa disso.
- Não altere nenhum arquivo de código.

## Passo 4: Relatório
Escreva em português do Brasil, neste formato:

1. **Resumo da mudança:** o que faz, em poucas linhas.
2. **Padrões identificados no projeto:** lista curta, com um exemplo de cada.
3. **Achados**, agrupados por severidade:
   - 🔴 **Crítico:** quebra a arquitetura, causa bug ou problema de segurança.
   - 🟡 **Aviso:** foge do padrão do projeto e deve ser corrigido.
   - 🔵 **Sugestão:** melhoria opcional de consistência ou legibilidade.

   Para cada achado: arquivo e linha, o problema, o padrão esperado (com referência) e a correção sugerida (com um trecho de código, se ajudar).
4. **Pontos positivos:** o que a mudança fez bem e de acordo com o padrão.
5. **Veredito:** aprovado / aprovado com ressalvas / precisa de ajustes, com uma frase de justificativa.

Mostre o relatório na resposta e salve também em `REVIEW-PADROES-<branch>.md` na raiz do projeto (troque `/` do nome da branch por `-`). Esse é o único arquivo que esta skill cria.
