# kleyton-plugins

Marketplace de plugins para o Claude Code. Cada plugin fica em uma pasta própria dentro de `plugins/` e é registrado no arquivo `.claude-plugin/marketplace.json`.

## Plugins

| Plugin | O que faz |
| --- | --- |
| `ai-writing-signs` | Aponta sinais de texto escrito por IA e reescreve o texto para soar natural, em português e inglês. |
| `project-patterns-review` | Revisa as mudanças da branch atual e aponta o que foge dos padrões que o próprio projeto já usa, citando o código de referência. |

## Instalação

No Claude Code, adicione o marketplace uma vez:

```
/plugin marketplace add kleytoncaires/claude-plugins
```

Depois instale o plugin que quiser:

```
/plugin install ai-writing-signs@kleyton-plugins
```

Para receber versões novas:

```
/plugin marketplace update kleyton-plugins
```

## Estrutura

```
.claude-plugin/
  marketplace.json          lista de plugins do repositório
plugins/
  ai-writing-signs/
    .claude-plugin/
      plugin.json           nome, versão e descrição do plugin
    skills/
      ai-writing-signs/
        SKILL.md            instruções da skill
        references/         material de apoio carregado sob demanda
        scripts/            scripts usados pela skill
    evals/                  casos de teste da skill
```

Para rodar os testes de um plugin:

```
claude plugin eval plugins/ai-writing-signs
```

## Como adicionar um plugin novo

1. Crie a pasta `plugins/<nome-do-plugin>/`.
2. Dentro dela, crie `.claude-plugin/plugin.json` com `name`, `version`, `description` e `author`.
3. Coloque as skills em `skills/<nome-da-skill>/SKILL.md`. O plugin também aceita `commands/`, `agents/` e `hooks/`.
4. Acrescente o plugin na lista `plugins` de `.claude-plugin/marketplace.json`, com `"source": "./plugins/<nome-do-plugin>"`.
5. Valide antes de enviar:

   ```
   claude plugin validate .
   ```

6. Ao alterar um plugin que já existe, aumente o `version` no `plugin.json` e no `marketplace.json` para que quem instalou receba a atualização.

## Usar a skill no claude.ai

O claude.ai não lê este marketplace. Para usar a skill lá, compacte a pasta da skill e envie o arquivo em Configurações → Capacidades → Skills:

```
cd plugins/ai-writing-signs/skills && zip -r ai-writing-signs.zip ai-writing-signs
```
