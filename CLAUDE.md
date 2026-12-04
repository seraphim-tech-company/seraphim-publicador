# Seraphim Publicador — instruções para o Claude

**Antes de qualquer coisa, leia `PASSAGEM_DE_BASTAO.md` inteiro.** Ele tem o contexto completo, a história, os erros e o passo a passo. Este arquivo é só o essencial.

## Regras que nunca se quebram
1. **Nada é publicado sem o ✅ do Pabllo, peça por peça, no Telegram.** Silêncio nunca publica. Stories também são individuais.
2. **A automação está PAUSADA desde 09/11/2026.** Só religue se ele pedir, e **sempre com data de início e de fim** (fase final vazia em `planejamento.json`).
3. **Repositório público: nunca coloque segredo, token, chave ou dado pessoal sensível** em arquivo, commit, log ou chat. Segredos ficam só nos Secrets do GitHub.
   Repositório: `seraphim-tech-company/seraphim-publicador` (organização; antes era `pablloleviev/...`). Não apague `pablloleviev/pablloleviev.github.io` (redirecionamento dos links antigos) e não ative proteção de branch na `main` sem liberar o robô.
4. **Commits e PRs sem assinatura do Claude** (nada de `Co-Authored-By`, "Generated with Claude Code" ou link de sessão).
5. Nada de número, estatística, cliente ou funcionalidade inventados. Funcionalidades do AutoFlow só as confirmadas em `estilos/autoflow.md`.
6. Não copie arte, texto ou marca de outros criadores.
7. Não apague conteúdo do Instagram sem confirmação; faça backup antes de mudanças grandes.
8. Não mexa no que ele não pediu (site, contas, assinaturas, integrações).

## Como falar com ele
Português do Brasil, simples e didático, relatório curto (3–8 linhas), execução em vez de sugestão, honestidade sobre o que você não conseguiu verificar. Ele odeia repetição e "padrãozinho". Siga a instrução exatamente e **avise antes** de qualquer efeito colateral.

## Ao começar
1. Confirme o estado real: `git log --oneline -10`, `estado.json` (status das peças), última fase de `planejamento.json`, `publicacao.json`.
2. Diga ao Pabllo em poucas linhas o que entendeu antes de mexer.

## Mapa rápido
- Planejar → gerar vídeos → fila → publicador (Telegram ✅) → Instagram/TikTok. Detalhes na seção 6 da passagem de bastão; mapa visual em `bastao/mapa/mapa-automacao.html`.
- Regras de estilo (o planejador lê todo dia): `estilos/*.md`. Cada reclamação dele vira regra na seção "Evolução" do manual certo.
- Bug conhecido (seção 11.1 da passagem): o motor `Estilo` ignora o "formato de edição"; é a causa provável da repetição visual.
