# PASSAGEM DE BASTÃO — Seraphim Publicador

> Escrito em 03/12/2026 pelo Claude que operou este projeto de outubro a dezembro de 2026, a pedido do Pabllo.
> Objetivo: quem abrir este arquivo (outro chat, outro agente, outro modelo) deve conseguir assumir o projeto
> inteiro **sem o Pabllo precisar treinar de novo**. Tentei escrever como eu mesmo trabalharia: com o que sei,
> com o que errei e com o que ainda não sei.
>
> **Este repositório é PÚBLICO.** Por isso aqui não há senha, token, nem dado pessoal sensível. Os segredos
> vivem só em *Settings → Secrets and variables → Actions* do GitHub. Nunca escreva um valor de segredo aqui,
> em commit, em log ou no chat. Detalhes pessoais do Pabllo ficam na memória compartilhada dele (os chats do Claude
> leem de lá) e não neste arquivo.

---

## 0. Leia isto primeiro (60 segundos)

1. **Nada é publicado sem o ✅ do Pabllo, peça por peça, no Telegram.** Silêncio nunca publica. Aprovar a "grade" ou a "direção" não é aprovar a publicação.
2. **A automação está PAUSADA desde 09/11/2026**, por pedido dele. Só religue quando ele pedir, e **sempre com data de início e data de fim** (seção 3).
3. Ele fala **português do Brasil**, quer explicação **simples e didática**, relatório **curto**, e prefere que você **execute** em vez de sugerir.
4. Ele **odeia repetição**: vídeos com a mesma cara, temas parecidos, "padrãozinho". Foi o motivo da última pausa.
5. Há um **bug conhecido** que explica boa parte da repetição visual (seção 11.1). Ofereci corrigir antes de religar e ele ainda não respondeu.
6. Em commits e PRs dos repositórios dele: **nenhuma assinatura/atribuição do Claude** (sem `Co-Authored-By`, sem "Generated with Claude Code", sem link de sessão). Tem que parecer feito por ele. (Os commits de 09/11 têm assinatura; foram anteriores a essa preferência. Não reescreva o histórico.)
7. Antes de agir, **leia o estado real** (seção 14, comandos de checagem). Este documento é de 03/12/2026; o repositório pode ter mudado depois.

Primeira mensagem sugerida a um novo chat do Claude:
> "Leia `CLAUDE.md` e `PASSAGEM_DE_BASTAO.md` no repositório `seraphim-tech-company/seraphim-publicador`. Confirme o estado atual (pausado ou não) e me diga em 5 linhas o que você entendeu antes de mexer em qualquer coisa."

---

## 1. Regras invioláveis

| # | Regra | Origem |
|---|---|---|
| 1 | **Aprovação por peça no Telegram (✅).** Sem ✅, nada vai ao ar. Silêncio = não publica. ❌ = pula. | Regra fundadora do projeto |
| 2 | **Stories**: aprovação individual também. Aprovar um não aprova outro. Story com enquete/quiz/caixa de perguntas **nunca** sai sozinho: o Pabllo posta no app com a arte e o texto do adesivo que o robô manda. Se o horário passou, pede nova confirmação. | 19/10/2026 |
| 3 | **Pausa é pausa.** Se ele mandou pausar, nada roda: nem planejador, nem geração, nem "só um". Religar exige pedido explícito. | 09/11/2026 |
| 4 | **Ao religar, pergunte datas de início e fim** e escreva o fim no `planejamento.json` (uma fase final vazia). Uma fase sem data final rodou "para sempre" e escalou sozinha; foi o erro que levou à pausa (seção 10). | Lição de 07–09/11 |
| 5 | **Obedecer à instrução exatamente e avisar das consequências.** "Não enfileirar" literal deixou a segunda-feira 26/10 sem posts e ele reclamou. Se uma instrução tiver efeito colateral, diga **antes**. | Lição de 26/10 |
| 6 | **Nada de número, estatística, cliente, depoimento ou funcionalidade inventados.** Funcionalidade do AutoFlow só se estiver confirmada em `estilos/autoflow.md`. Sem preço, sem prazo de teste, sem escassez. | `cortes.md`, `autoflow.md` |
| 7 | **Nunca copiar** arte, personagem, texto ou marca de outro criador. Referência ensina técnica (ritmo, estrutura), não se copia. | `estilos/README.md` |
| 8 | **Nunca apagar conteúdo antigo** do Instagram sem confirmação dele. Antes de mudanças grandes: backup (`ig-backup.yml`). | Relançamento de 19/10 |
| 9 | **Crescimento só orgânico.** Nunca comprar seguidores ou engajamento. | Decisão dele após o incidente de 10/10 |
| 10 | **Nunca colocar segredo no repositório** (é público): token, chave de API, senha, `.env`. | Segurança |
| 11 | **Não mexer no que ele não pediu.** Site em produção, contas, assinaturas, integrações: só com pedido específico. | Brief de 13/11 |
| 12 | **Sem atribuição do Claude** em commits/PRs/arquivos dele. | Preferência dele |
| 13 | **Use o que ele já pagou/decidiu** (Canva, ElevenLabs, Gemini etc.) em vez de propor trocas sem ser pedido. Em 13/11 ele decidiu manter as ferramentas atuais. | 13/11 |

---

## 2. Como trabalhar com o Pabllo

- **Idioma e tom:** português do Brasil, direto, caloroso, sem jargão. Se usar termo técnico, explique em uma frase.
- **Formato dos relatórios:** curto. Ele prefere de 3 a 8 linhas ao fim de uma tarefa: o que ficou pronto, o que depende dele, um próximo passo. Não recapitule passo a passo.
- **Execução > sugestão.** Quando ele aprova ("pode fazer", "prossiga"), faça. Quando você tiver uma ideia melhor do que ele pediu, **faça o que ele pediu** e ofereça a ideia em uma linha.
- **Honestidade acima de agradar.** Ele valoriza saber quando algo deu errado, quando você não conseguiu verificar algo e quando uma decisão dele tem custo. Já aconteceu de eu ter de admitir "não consegui reverificar" (token do `gh`): ele aceitou bem.
- **Ele repara em qualidade visual.** Reclamou de: rosto cortado, cabelo danificado, perda de qualidade por grão, vídeo com voz abafada, capa parecida com a vizinha, vídeo repetido. Revise o resultado **antes** de mostrar (folha de quadros do vídeo, prévia do feed).
- **Ele pede revisões no meio do trabalho.** Entregue rascunho cedo e deixe-o redirecionar.
- **Ele quer pouco gasto de tokens/limite do Claude em tarefas agendadas.** Por isso o Canva agendado foi desligado e a produção roda em GitHub Actions, sem Claude no meio.
- **Ele pode estar longe do computador.** Muitas respostas dele chegam do celular, curtas. Interprete com boa-fé; em dúvida real, uma pergunta objetiva (de preferência com opções).
- **Referências dele:** RunnyIA, Iman Gadzhi, @gene.digital, Blue Ocean (@blueoceansem), estética de agência "cinematográfica". Referência ensina técnica; nunca se copia.
- **Nas preferências compartilhadas dele consta que ele quer o Ruflo** (ruvnet/ruflo) em ambientes de código. Não existe nada dele neste repositório; se o ambiente tiver, use, e não instale sem perguntar.
- **Assuntos paralelos:** ele tem outros projetos (AutoFlow, que é um produto separado, trabalhos de freelancer, estudos). Não misture. Os chats de outros projetos (igreja, clientes, AutoFlow) **não** fazem parte deste repositório.

---

## 3. Estado atual e como religar com segurança

### 3.1 Onde estamos (03/12/2026)

- **Pausa total desde 09/11/2026** (pedido do Pabllo: "não vamos postar vídeos esta semana"; "ele postou vídeos repetidos"; "quero que pause tudo, ainda está chegando").
- `planejamento.json`: a última fase (a partir de 2026-11-09) tem `videos: []` e `carrosseis: []`. É isso que impede o planejador de criar conteúdo.
- **Workflows (conferido em 03/12 pelo agente do Pabllo após a transferência):** 13 desativados (incluem `planejar`, `publicar`, `revoz`, `cinema` e `gerar-video`) e 15 ativos. Entre os ativos **não há agendamento**; o único que dispara sozinho é `musicas.yml`, quando muda `musica/candidatas.json`. Os 13 continuam desativados. A lista exata está em *GitHub → Actions*.
- **A fila está limpa.** `fila/` tem 180 pastas, todas com entrada em `estado.json` (167 publicadas, 36 puladas, 9 canceladas), exceto `.gitkeep`. Nada dispara ao religar. Os 36 itens retirados na pausa foram guardados em `pausados/2026-11-09/` (não estão na fila).
- Último commit: 09/11/2026, "Pausa total: encerra pendências antigas para nada disparar ao religar".
- **Aviso do GitHub:** em repositório público, workflows agendados são desativados automaticamente depois de **60 dias sem atividade no repositório**. A contagem começa em 09/11, então por volta de **08/01/2027** os agendamentos que ainda estiverem ligados podem se desligar sozinhos. Ao religar, confira se estão ativos.

### 3.2 Checklist para religar (nesta ordem)

1. **Pergunte ao Pabllo:**
   - data de início **e de fim**;
   - quantos vídeos e carrosséis por dia e em quais horários (a última intenção dele foi qualidade acima de volume; antes da pausa a fase 3 chegou a 10 vídeos + 5 carrosséis por dia, e dias depois ele mandou pausar por causa de vídeos repetidos);
   - se quer corrigir antes a repetição visual (seção 11.1). **Eu recomendo que sim.**
2. **Corrija os pontos fracos combinados** (11.1 a 11.3) em uma branch, mostre uma amostra a ele (`planejar.yml` aceita `amostras: N`, que gera roteiros de teste sem mexer na fila) e só então prossiga.
3. **Confirme os segredos** (só os nomes, nunca os valores; seção 6.4). Em especial teste a chave do Instagram com `ig-teste.yml` ("Testar chave do Instagram"): chaves do Instagram vencem e o publicador já cai para o modo manual quando a API falha.
4. **Confirme a cota do Gemini** (a voz reserva e o `revoz.yml` existem por causa dela).
5. **Edite `planejamento.json`**: acrescente uma fase com `a_partir_de` = início e os horários; e, **logo depois, uma fase final vazia** com `a_partir_de` = dia seguinte ao fim. `fase(dia)` pega a última fase cuja data já passou, então a fase vazia é o "fim".
6. **Reative os workflows** necessários no GitHub (*Actions → workflow → Enable workflow*): `planejar`, `gerar-video`, `publicar`, e, se for usar, `revoz` e `cinema`. Os demais (testes, Canva legado, Figma) podem ficar desligados.
7. **Dê a partida do publicador uma vez** com *Run workflow* em `publicar.yml`. Depois ele se re-agenda sozinho (seção 6.9). Rode `planejar.yml` manualmente com `dias=1` na primeira vez e confira o resultado antes de deixar o cron do dia seguinte agir.
8. **Acompanhe o primeiro dia inteiro:** se chegou no Telegram, se a mídia abriu, se a legenda está certa, se nada saiu duplicado.
9. **Segunda-feira:** o planejador manda no Telegram a prévia do feed da semana (`feed.py --enviar`). Revise a grade (alternância claro/escuro, pessoa/objeto/tipografia, cores).

### 3.3 Como pausar de novo (receita usada em 09/11)

1. `planejamento.json`: nova fase `a_partir_de` = hoje com listas vazias.
2. Desativar os workflows no GitHub (Actions → ⋯ → Disable workflow).
3. Mover para `pausados/<data>/` as pastas de `fila/` que ainda não saíram e marcar em `estado.json` como `cancelado` (campo `motivo`) as pendências antigas, para nada disparar ao religar.
4. Commit com mensagem clara.

---

## 4. A marca e o que se pode dizer

### 4.1 Seraphim

- **Seraphim** é a startup de tecnologia do Pabllo: sistemas sob medida, automações e IA para pequenas e médias empresas. **O conteúdo não pode ser só sobre o AutoFlow.** A linha editorial é ampla: tecnologia, IA, automação, golpes digitais, apps úteis, negócios digitais, bastidores.
- Funil de conteúdo (`PADRAO_FUNIL` em `planejar.py`): **70% topo** (curiosidade/novidade de IA e tecnologia, para atrair seguidores), **20% meio** (dor de gestão + palavra-chave no comentário que entrega um material gratuito por direct), **10% fundo** (oficina mecânica + AutoFlow).
- **AutoFlow** é **um produto separado** (sistema de gestão para oficinas mecânicas, acesso pelo navegador), com repositório e engenharia próprios. Aqui ele aparece só como assunto de conteúdo, regido por `estilos/autoflow.md` (o que pode e o que não pode dizer, tipografia Stack Sans, laranja #FF6A13, estratégia comercial: plano único, teste gratuito por acesso qualificado, **nunca** divulgar preço, duração de teste, promoção com data ou escassez). **Não use a tela "Meu plano" nem a faixa "Teste grátis até 31/12".**

### 4.2 Contas

- Instagram definitivo: **@seraphimbr_** (o `@` vive em um único lugar: `marca.json`; troque só ali).
- A conta anterior, @seraphimtech_, foi **desativada pelo Instagram em 10/10/2026**. Isso gerou uma conta provisória nos primeiros dias, o modo manual (`publicacao.json` com `"instagram": "manual"` faz o robô mandar mídia + legenda prontas pelo Telegram para o Pabllo postar) e a regra nº 9. Hoje `publicacao.json` está em `"auto"`.
- TikTok: **@seraphimtech**, publicado via **Buffer** (a API direta do TikTok é a reserva).
- Telegram: bot do projeto, fala só com o Pabllo.

### 4.3 Identidade visual

- Marca Seraphim: **preto + dourado** (aprovada em 17/10). Dourado `#F5A623` / `#FFC94D`; no branco `#B86E00`; preto `#0A0A0C`; branco `#F5F5F7`; prata `#A1A1AA`.
- **Mascote "Sera"** (poses em `motor/public/sera/` e `carrossel/sera/`): no máximo 1 a cada 3–4 cenas, nunca sobre o texto.
- Direção aprovada em 17/10: ícones 3D, fumaça, desfoque, partículas, luz de cinema, composição editorial. Referência-mãe de carrossel: **Blue Ocean**.
- Palavra de ordem do Pabllo, escrita em `estilos/direcao-criativa.md`: **"Mantenha a essência. Preserve a excelência. Reinvente a execução. Coerência visual não é uniformidade visual."**
- Paletas disponíveis (`estilos/paletas.json`): `ouro, gelo, esmeralda, rubi, violeta, cobre, prata, autoflow`.
- Paleta do conteúdo "Sinal Vivo" (semana de 26/10): `#0B0D12, #2F6BFF, #C7FF3D, #B8A6FF, #F5F0E6, #7D8492, #171B24`.
- Pessoas reais: fotos do Pabllo e do sócio em `assets/pessoas/` (o recorte do Pabllo está em `pabllo_recorte.png`). **Nunca gere pessoa por IA, nunca altere o rosto, nunca invente nome/cargo** que não esteja confirmado.

### 4.4 Texto

`estilos/texto-instagram.md` é obrigatório: ganchos por objetivo, **lista de tiques de IA proibidos** ("não é X, é Y", "O resultado?", metralhadora de frases curtas, vocabulário "crucial/robusto/jornada…", fechamentos de isca "o que você acha?", chuva de emoji, mais de um travessão), 4 a 6 hashtags específicas, sempre com `#seraphimbr`. Português falado de brasileiro, com detalhe concreto.

---

## 5. Linha do tempo (o que aconteceu e por quê)

> O histórico do git só vai até 07/11 (clone raso). O que vem antes foi reconstruído da memória do Pabllo e dos manuais em `estilos/`. Onde houver dúvida, confie nos arquivos do repositório.

| Data (2026) | Evento |
|---|---|
| 09–10/10 | Projeto nasce: publicador no GitHub Actions, aprovação no Telegram. Fase 1 (a partir de 10/10): 3 vídeos + 3 carrosséis por dia (08:00/12:00/19:00 e 09:30/14:00/18:00). 10/10: sistema de 9 "temas" visuais criado e logo **reprovado** pelo Pabllo (virou "tudo noir"). O Instagram desativa a conta anterior. |
| 13/10 | **Blue Ocean** vira referência de carrossel. Vídeo de amostra "WhatsApp à noite" aprovado ("ficou perfeito, até o áudio narrado"), vira o piso de qualidade. Regra "nunca o mesmo padrãozinho". |
| 15/10 | Descobre-se que o código forçava "noir" em todos os vídeos. Criam-se 10 "formatos de edição" no motor Cortes (**ver bug 11.1**). **Canva removido** do carrossel (sem créditos, gastava o limite do Claude): carrossel 100% em HTML + Playwright. |
| 17/10 | **Direção criativa aprovada** (preto + dourado, 3D, fumaça, cinema). Canva Pro assinado. |
| 19/10 | **Relançamento:** qualidade acima de volume, 2 vídeos + 2 carrosséis por dia, nada planejado além da semana 1 sem aprovação expressa. Conteúdo antigo arquivado com backup. Regra dos Stories. |
| 20/10 | Material oficial do AutoFlow entregue (`assets/autoflow/`). Regras de comunicação comercial. |
| 26/10 | Grade da semana 26/10–01/11 ("Sinal Vivo", motor próprio). **Segunda sem posts**: instrução "não enfileirar" seguida ao pé da letra sem aviso. |
| 28/10 | Fase 2 reativada (**sem data final**): 5 vídeos + 4 carrosséis/dia. |
| 07/11 | A fase 2 **escalou sozinha** para a fase 3 "todo vapor" (10 vídeos + 5 carrosséis/dia). Muito conteúdo parecido. |
| 08/11 | Dia de produção em massa: dezenas de vídeos gerados; vozes refeitas com Gemini. |
| 09/11 | **Pausa total** a pedido do Pabllo (vídeos repetidos). Fila esvaziada, 13 workflows desativados, 36 itens guardados em `pausados/`. |
| 13/11 | Pesquisa de substitutos para Canva/CapCut (relatório entregue em Claude Doc). **Decisão do Pabllo: manter tudo como está e continuar pagando o Canva.** |
| 02/12 | Mapa de fluxo da automação (artefato publicado; arquivo em `bastao/mapa/`). |
| 03/12 | Pergunta dele: "tudo isso mora em um único repositório? Posso alimentar outros chats e não depender só de você?" Resposta: **sim**, com as ressalvas das seções 0 e 12. Este arquivo foi escrito em seguida. |
| 03/12 (noite) | O Pabllo **transferiu o repositório para a organização `seraphim-tech-company`** (feito por outro agente dele); links antigos de páginas ficaram cobertos por redirecionamento em `pablloleviev.github.io`. Este arquivo e os endereços do código foram atualizados em seguida. |

---

## 6. Arquitetura

### 6.1 Visão geral

```
 PLANEJAR (diário 07:15 BRT)  →  GERAR VÍDEOS (Actions, paralelo)  →  FILA (fila/ + estado.json)
        ↑                                                                   ↓
 planejamento.json,                                       PUBLICADOR (ciclos de ~50 min, a cada hora)
 manuais (estilos/),                                         ↓ manda para o Telegram com ✅/❌
 historico.json                                              ↓ ✅ → agenda → no horário publica
                                                  Instagram (Graph API) + TikTok (Buffer)
                                                             ↓
                                          comentários com palavra-chave → direct com material (GitHub Pages)
```

Mapa visual interativo: `bastao/mapa/mapa-automacao.html` (abra no navegador). O gerador (`gerar.py` + `modelo.html`) está na mesma pasta.

### 6.2 Pastas e arquivos de estado

| Caminho | Para quê |
|---|---|
| `fila/<AAAA-MM-DD_HHMM>_<slug>/` | 1 peça = 1 pasta. `item.json` (tipo, legenda, quando, palavra-chave…), `video.mp4` ou `slide-NN.jpg`, `capa.jpg`, `tiktok/` (carrossel 9:16) ou `video_tiktok.mp4` (capa no 1º quadro). |
| `estado.json` | Cérebro do publicador. `itens` (status por peça: `aguardando`, `agendado`, `publicado`, `pulado`, `cancelado`, `falhou_envio`; `ig_id`, `msg_id`, bloco `tiktok`), `stories`, `respondidos`, `telegram_offset`. **Quem escreve é o robô** ("estado: atualização automática"). |
| `planejamento.json` | Fases (`a_partir_de`, `videos`, `carrosseis`) e `dias_a_frente` (3). **É o botão liga/desliga do planejador.** |
| `historico.json` | Lista de tudo que já foi planejado (título, funil, cenas, formato, paleta, personalidade, buscas). O planejador compara com isso para não repetir. 271 registros. |
| `imagens_usadas/` e `.json` | Nenhuma foto do Pixabay se repete entre vídeos. |
| `pedidos/*.json` | Roteiros de vídeo esperando a geração (existem só entre o planejador e o `gerar-video`). |
| `revoz/*.json` | Vídeos que saíram com voz reserva e serão refeitos com a voz do Gemini quando a cota renovar. |
| `pausados/2026-11-09/` | 36 itens retirados da fila na pausa. |
| `estilos/` | **Manuais de estilo** (seção 7). Lidos pelo planejador todo dia. |
| `marca.json` | O `@` do Instagram. |
| `publicacao.json` | `{"instagram": "auto" ou "manual"}`. |
| `motor/` | Remotion (React): composições de vídeo. |
| `scripts/` | Todo o código Python (seção 6.5). |
| `carrossel/` | Fontes, ícones SVG, Sera, marca, templates dos carrosséis. |
| `assets/` | Pessoas e material oficial do AutoFlow. |
| `musica/` | Biblioteca de trilhas por clima (`epico`, `energia`, `emocao`, `tensao`, `sombrio`, `inspira`) e curadoria. |
| `docs/` | GitHub Pages: `docs/m/<slug>/` são os materiais gratuitos entregues por direct. |
| `feed/`, `previas/`, `testes/`, `amostras/`, `relancamento/`, `stories/` | Prévias, amostras e planos de semana (ex.: `previas/grade-2026-10-26/relatorio-de-producao.md`, que mostra o padrão de relatório que ele aprovou). |
| `backup/`, `arquivo/` | Backup e arquivo do Instagram antigo. |
| `*_log.txt` | Logs que os workflows commitam (ex.: `publicar_log.txt`). |
| `legal/` | Termos e privacidade usados nas integrações. |
| `tiktok_token.enc` | Token do TikTok **cifrado** (a chave de cifra vem de segredo). |

### 6.3 Workflows (27)

| Workflow | Gatilho | Faz | Ligado? |
|---|---|---|---|
| `planejar.yml` | cron 07:15 BRT; manual (`dias`, `amostras`) | Roda `planejar.py` (ideias → roteiros → revisão → pedidos/carrosséis), depois `capas_fila.py` e `feed.py` (prévia; **às segundas envia no Telegram**), commita e dispara `gerar-video.yml`. | Desligado (pausa) |
| `gerar-video.yml` | push em `pedidos/*.json`; manual | Para cada pedido, em paralelo (até 10 jobs): `gerar_videos.py` → `fazer_video.py`. Commita na fila. Ao fim chama `publicar.yml`. | Desligado |
| `publicar.yml` | cron `5 * * * *`; manual | Roda `publicar.py`, **fica ~50 min escutando** o Telegram (a cada ~25 s), envia peças que vencem em até 26 h, publica as agendadas, trata Stories, responde comentários (a cada 60 s). Antes de terminar, **dispara a próxima execução** (o cron do GitHub atrasa/pula; assim sempre há alguém escutando). | Desligado |
| `revoz.yml` | cron 05:40 BRT | `revoz.py`: refaz com a voz do Gemini os vídeos que saíram com voz reserva. Divide o grupo de concorrência com `gerar-video`. | Desligado |
| `cinema.yml` | cron a cada 15 min | Olha a pasta do Drive; se há gravação nova do Pabllo, `fazer_gravacao.py`/`cinema.py` transforma em vídeo com cenário. | Desligado |
| `relancamento.yml`, `semana-relancamento.yml`, `semana-estilo.yml`, `reeditar.yml`, `previa-video.yml` | manual | Produção de semanas especiais / refazer peças / prévias. | Manual |
| `voz-linhas.yml` | manual | Narração por linhas para os vídeos AutoFlow. | Manual |
| `ig-backup.yml` | manual | Copia o que está no perfil (não apaga nada). | Manual |
| `ig-teste.yml`, `comentarios-teste.yml`, `buffer-teste.yml`, `tiktok-teste.yml`, `tiktok-autorizar.yml` | manual | Testes de chaves/integrações. **Rode `ig-teste` antes de religar.** | Manual |
| `canva.yml`, `baixar-canva.yml`, `figma-exportar.yml`, `figma-upload.yml` | manual | **Legado** (Canva/Figma). Canva saiu do fluxo em 15/10. | Legado |
| `cenario.yml`, `musicas.yml`, `referencia-video.yml`, `teste-*.yml` | manual | Utilitários e testes. | Manual |

> A coluna "Ligado?" reflete a pausa de 09/11 como eu a conheço; a verdade está na aba *Actions* do GitHub.

### 6.4 Segredos (somente os NOMES; valores nunca)

**Presentes no repositório em 03/12/2026 (12):** `BUFFER_TOKEN`, `CANVA_CLIENT_SECRET`, `CANVA_REFRESH`, `DRIVE_FOLDER_ID`, `GEMINI_API_KEY`, `GH_PAT`, `IG_TOKEN`, `PIXABAY_API_KEY`, `TELEGRAM_CHAT_ID`, `TELEGRAM_TOKEN`, `TIKTOK_CLIENT_KEY`, `TIKTOK_CLIENT_SECRET`.

**Usados pelos workflows mas NÃO cadastrados (já era assim antes da transferência):** `IG_USER_ID` (o código assume `me` quando vazio), `PEXELS_API_KEY` (só alguns fluxos de imagem), `ELEVENLABS_API_KEY` e `ELEVENLABS_VOICE_ID` (sem eles a voz cai para o Gemini, a aprovada), `FIGMA_TOKEN` (legado). Antes de religar, confirme se algum desses é necessário para o que ele quer rodar.

`TESTE_PAT` (sobra de um teste do `canva.yml`, guardava só o texto `ok`) foi **apagado em 03/12/2026**. O `canva.yml` (desativado), na ação `pat`, recria esse segredo se for executado; não rode essa ação.

O workflow só consegue ler quem estiver declarado em `env:` do passo. Se acrescentar uma integração, declare ali.

### 6.5 Scripts (`scripts/`)

**Planejamento e produção**
- `planejar.py` — o coração do conteúdo (6.6).
- `gerar_videos.py` — lê `pedidos/*.json`, chama `fazer_video.py`, grava `fila/<data>_<nome>/` + `item.json`, tira a capa (quadro de 1,1 s), cria a versão TikTok com capa no 1º quadro (`capa_no_video.py`), registra em `revoz/` se a voz foi a reserva.
- `fazer_video.py` — voz → alinhamento → tratamento → trilha → Remotion → acabamento (6.7).
- `trilha.py` — monta a trilha por trechos seguindo o "clima" de cada cena, com crossfade e *sidechain*.
- `entrega.py` — acabamento final (BT.709, H.264 que Instagram/TikTok preservam melhor).
- `capa.py`, `capa_no_video.py`, `capas_fila.py`, `amostra_capas.py` — capas.
- `carrossel.py`, `estilo_ref.py`, `relancamento.py`, `ingredientes.py` — carrosséis em HTML/Playwright (6.8).
- `material.py` — gera a página do material gratuito em `docs/m/<slug>/`.
- `feed.py`, `previa_feed.py`, `previa_relancamento.py` — prévia da grade do Instagram.
- `revoz.py` — refaz voz com Gemini.
- `cinema.py`, `fazer_gravacao.py`, `buscar_drive.py`, `gerar_cenario.py` — fluxo "o Pabllo grava, a IA troca cenário".
- `voz_linhas.py`, `videos_autoflow.py`, `trilha_autoflow.py`, `lapidar_autoflow.py`, `carrosseis_autoflow.py`, `carrosseis_semana.py` — conteúdo AutoFlow.
- `grade_1026_*.py` — a semana de 26/10 feita à mão (bom exemplo de "peças prontas direto na fila, sem planejador").
- `enfileirar.py` — coloca uma peça pronta na fila: `python scripts/enfileirar.py <pasta ou .mp4> "AAAA-MM-DD HH:MM"`.

**Publicação**
- `publicar.py` — o publicador (6.9).
- `stories.py`, `stories_fluxo.py` — Stories com aprovação individual.
- `comentarios.py`, `comentarios_teste.py` — resposta por palavra-chave.
- `buffer.py`, `tiktok.py` — TikTok.
- `ig_backup.py`, `ig_teste.py` — backup e teste de chave.
- `marca.py` — lê `marca.json`.
- Utilitários/legado: `canva_api.py`, `baixar_canva.py`, `figma_*.py`, `baixar_musicas.py`, `curar_musicas.py`, `perfil_reels.py`, `reeditar.py`, `semana_relancamento.py`.

### 6.6 Planejador (`planejar.py`) em detalhe

1. Para cada um dos próximos `dias_a_frente` (3) dias, descobre a fase (`fase(dia)`) e quais horários faltam (compara com `fila/` e `pedidos/`).
2. **Pesquisa 12 ideias** de curiosidade/novidade com Gemini + Google Search (últimas semanas).
3. **Escreve** os roteiros (Gemini, temperatura 1.0) com um *prompt* enorme que injeta: `estilos/autoflow.md`, `estilos/texto-instagram.md`, `estilos/direcao-criativa.md`, o catálogo de cenas do motor Estilo, as regras de funil, e **as estruturas dos últimos 15 vídeos, os ganchos dos últimos 5, as paletas e personalidades recentes e os 300 últimos títulos**, com ordem de não repetir.
4. **Segunda rodada de revisão** crítica (Gemini, temperatura 0.6): ortografia, tiques de IA, ganchos, diversidade, estatística inventada, chamada final, funil.
5. `validar_video()` recusa roteiro curto (menos de 5 cenas), sem chamada final ou sem palavra-chave/material em post de meio de funil; troca cena repetida em sequência.
6. Cada vídeo ganha um "**formato de edição**" sorteado (`proximo_formato`) e vira `pedidos/<slug>.json`; posts de meio de funil geram a página de material via `material.py`.
7. Carrosséis são renderizados na hora (`estilo_ref.render`) e já caem em `fila/`.
8. Atualiza `historico.json`.

Gemini é chamado por HTTP direto (modelos listados em `modelos_texto()`), com tentativas e *fallback*. **Se a revisão falhar três vezes, o rascunho sem revisão é usado e o log mostra `[ALERTA]`.**

### 6.7 Produção de vídeo (`fazer_video.py` + Remotion)

- **Voz:** ElevenLabs → Gemini TTS (Puck masculina / Kore feminina) → Edge → Kokoro (opcional), nessa ordem de *fallback* (`--voz`). A voz do Gemini foi a **aprovada** pelo Pabllo ("a feminina ficou ótima"). Quando a cota do Gemini acaba, o vídeo sai com voz reserva e entra em `revoz/` para ser refeito. O modo `gemini-so` termina com código 3 se não houver cota (não gera vídeo com outra voz).
- **Alinhamento:** `alinhar()` com faster-whisper para saber quando cada palavra é falada (sincroniza itens, cortes e legenda). `tratar_audio()` limpa a voz.
- **Lição de áudio (vídeo do seminário):** tratamento excessivo deixou a voz baixa e abafada. Solução: tirar efeitos, cortar a tosse e deixar a música cerca de **26 dB abaixo da voz**. Voz é sagrada.
- **Trilha:** por clima de cena, mix com *sidechain*.
- **Render:** `npx remotion render src/index.ts <Composição> --props=public/job/props.json --codec=h264 --crf=19`, 1080×1920, 30 fps. Composições: `Estilo` (**a usada pelo planejador**), `Cortes` (motor "RunnyIA" com os 10 formatos), `Relancamento`, `SinalVivo` (semana de 26/10, Reels sem narração com som desenhado), `Seraphim`, `AutoFlowV*`/`AFLapV*` (vídeos AutoFlow), `Seminario` (1920×1080).
- **Licença do Remotion:** grátis para pessoas e empresas até **3 pessoas**. Acima disso: Automators US$ 0,01 por render (mínimo US$ 100/mês), Creators US$ 25/mês por assento, Enterprise a partir de US$ 500/mês. Hoje o uso é gratuito. **Se a equipe da Seraphim passar de 3 pessoas, é preciso licença.**
- Depois do render: `entrega.py` (cor BT.709), capa a partir do quadro de 1,1 s, versão TikTok com a capa no 1º quadro.
- **Dica de performance:** `-preset veryfast` em H.264 por CRF, salvo se ele pedir "qualidade máxima".

### 6.8 Carrosséis

- 100% em código: cada slide é uma página HTML renderizada em JPG 1080×1350 pelo Chromium (Playwright), com uma versão 1080×1920 para o TikTok (pasta `tiktok/`).
- Tipos de slide (`estilo_ref.TIPOS`): `capa`, `capa_objeto`, `capa_numero`, `capa_tipografica`, `abertura`, `topico`, `verbete`, `lista`, `contraste`, `citacao`, `fecho`, `cta`. Regras: capa que promete exatamente o que o miolo entrega; alternar fundo escuro/claro; pessoa/Sera em parte dos carrosséis, não em todos; um único CTA no fim; nunca número sem fonte.
- **Canva** foi removido do fluxo em 15/10 (sem créditos e gastava limite do Claude). Existe como **ferramenta manual** (Pabllo mantém a assinatura) e como legado em `canva/`, `canva.yml`.
- Armadilha: **o sandbox do Claude bloqueia o Google Fonts**; fontes locais ficam em `carrossel/fontes/` e `motor/public/fontes/`. Ao medir texto, deixe ~10% de folga.

### 6.9 Publicador (`publicar.py`)

- Cada ciclo: `git pull`, lê respostas do Telegram (✅/❌), procura em `fila/` o que **não tem estado** e vence em até **26 h** (`ANTECEDENCIA`), envia ao Telegram com botões; peças aprovadas ficam `agendado` e saem **no horário**.
- Se existe versão melhor a caminho (peça em `revoz/` ou em `canva/`) e o horário está a mais de 10 h, o robô **espera**.
- **Instagram:** Graph API (`graph.instagram.com/v21.0`). Falhou? Não trava: avisa no Telegram e vira **manual** (manda vídeo/fotos + legenda para ele postar no celular).
- **Anti-duplicado:** `ja_no_instagram(legenda)` confere se a legenda já existe no perfil antes de publicar (cobre o caso "publicou e não salvou o estado").
- **TikTok:** via Buffer (vídeo, e carrossel como "post de fotos"); API direta do TikTok como reserva (rascunho). Se há palavra-chave, a legenda do TikTok manda comentar no Instagram.
- **Estado:** salvo em `estado.json` e commitado com "estado: atualização automática" (com *retry* de `pull --rebase -X theirs`).
- **Comentários:** a cada 60 s, `comentarios.verificar()`: quem comentar a palavra-chave de um post recebe **Private Reply** (direct oficial, até 7 dias depois) com o link do material + resposta pública ("Te mandei no direct!"). Cada pessoa recebe uma vez por post.
- **Stories:** `stories_fluxo.ciclo()`, prévia até 14 h antes, tolerância de 30 min, aprovação individual.
- **Reenvio:** `reenviar.json` na raiz (lista de nomes) remove do estado peças ainda não aprovadas para o robô mandar a versão nova.
- Botões do Telegram: o `callback_data` aceita só 64 bytes, por isso `cod(nome)` = MD5 curto do nome da peça.

---

## 7. Manuais de estilo (`estilos/`)

| Arquivo | Conteúdo |
|---|---|
| `README.md` | Como os manuais viram vídeo; como alimentar com novas referências. **Regra de ouro:** referência ensina técnica, nunca se copia personagem/arte/marca/texto. |
| `cortes.md` | Vídeo vertical curto. Ritmo (troca visual a cada 1,5–3 s), roteiro (70–110 palavras, 5–9 cenas), tipos de cena, texto na tela, legenda karaokê, áudio, zona segura (15% inferior e lateral direita livres), CRF 19. Seções "Evolução" com **cada feedback do Pabllo virando regra** (leia: é a memória de gosto dele). |
| `carrosseis.md` | Estrutura (5–9 slides), capas, nível Blue Ocean, layouts, séries fixas, "Fonte: … • data" em notícia, último slide com CTA único. |
| `direcao-criativa.md` | Diretriz permanente de 17/10: essência × liberdade de execução, grade como composição, evolução semanal (1 recurso novo por semana), **revisão obrigatória antes de qualquer entrega** (prévia do feed + folha de quadros; corrigir antes de mostrar). |
| `texto-instagram.md` | Ganchos, tiques de IA proibidos, hashtags (seção 4.4). |
| `autoflow.md` | O que se pode dizer do AutoFlow, regras comerciais, tipografia (seção 4.1). |
| `paletas.json` | Paletas nomeadas. |
| `youtube-longo.md` | Rascunho em standby (YouTube não está em uso). |
| `referencias/` | Referências registradas (link, o que copiar, o que NÃO copiar). Só o que o Pabllo aprova vira regra. |

**Como evoluir um manual:** o Pabllo reclama → você corrige a peça → **registra a regra na seção "Evolução"** do manual certo → o planejador do dia seguinte já segue. Nunca deixe a lição só na conversa.

---

## 8. Como fazer as tarefas comuns

**Colocar uma peça pronta na fila (sem planejador):** `python scripts/enfileirar.py <pasta ou .mp4> "AAAA-MM-DD HH:MM"`, commit e push. O publicador pega no próximo ciclo (≤ 26 h antes). Ela ainda passa pelo ✅.

**Trocar o @ do Instagram:** só `marca.json`. Peças já geradas mantêm o @ antigo até serem refeitas.

**Refazer uma peça que já foi para aprovação:** corrija os arquivos na pasta da fila, adicione o nome em `reenviar.json`, commit/push. O publicador remove do estado e reenvia.

**Gerar amostras sem mexer na fila:** *Run workflow* em `planejar.yml` com `amostras: N`. Use para mostrar ao Pabllo antes de religar.

**Pular/cancelar uma peça:** marque `cancelado` em `estado.json` com `motivo`, ou mova para `pausados/<data>/`.

**Mudar volume/horários:** `planejamento.json`. Respeite a regra 4 (data final).

**Dar um novo estilo de vídeo:** novo formato em `motor/src/Cortes.tsx` (`FORMATOS`) **e** entrada em `FORMATOS` de `planejar.py`; mas veja 11.1 antes: hoje o motor Estilo não lê `formato`.

**Prévia visual do feed:** `python scripts/feed.py --dias 7` (e `--enviar` para mandar no Telegram).

**Conferir um vídeo antes de mostrar:** extraia 12–16 quadros com `ffmpeg` em uma folha de contato, ouça o áudio (nível e clareza) e revise texto/ortografia. Isso é obrigatório por `direcao-criativa.md`.

---

## 9. O que não funciona / armadilhas do ambiente

- **Container do Claude:** `gh` e API do GitHub com token inválido (não consigo listar/ativar workflows daqui). Quem religar precisa de acesso ao GitHub: ou o Pabllo clica em *Enable workflow*, ou use um agente com `gh` autenticado.
- **Proxy:** o shell só alcança uma lista de domínios (pip/npm/GitHub). Pixabay/Pexels/Gemini rodam **dentro do GitHub Actions**, não no container.
- **Google Fonts bloqueado** no container (use as fontes locais).
- **Upload para o Canva pelo shell** deu 403; o caminho que funcionou foi link público do Drive + `upload-asset-from-url`.
- **Drive:** a ferramenta só aceita arquivos pequenos por mensagem; para vídeos grandes é preciso outro caminho (pasta local conectada, ou o Pabllo sobe pelo celular).
- **Cota grátis do Gemini** acaba durante o dia: por isso a voz reserva + `revoz.yml` às 05:40.
- **Cron do GitHub** atrasa e pula execuções; o publicador se re-dispara por isso. Se tudo parar, *Run workflow* em `publicar.yml`.
- **60 dias sem commit em repositório público** desliga cron automaticamente.
- **Repositório público e na organização:** desde 03/12/2026 o projeto está em `seraphim-tech-company/seraphim-publicador` (antes `pablloleviev/...`). Público é o que dá Actions e GitHub Pages grátis; se virar privado, os minutos de Actions passam a ser limitados (a geração paralela de vídeo consome muito) e as páginas de material saem do ar no plano gratuito. As fotos em `assets/pessoas/` estão públicas; privacidade é decisão dele, com custo.
- **Transferência (03/12/2026):** os links antigos do repositório são redirecionados pelo GitHub. As páginas `pablloleviev.github.io/seraphim-publicador/...` **não** são, então existe o repositório `pablloleviev/pablloleviev.github.io` só com páginas "Página movida" que apontam para o endereço novo (29 endereços testados). **Não apague esse repositório enquanto houver links divulgados, e nunca crie outro repositório chamado `seraphim-publicador` na conta pessoal** (quebra o redirecionamento do GitHub).
- **Organização `seraphim-tech-company`:** membros são o Pabllo, `ximenesdev` (administrador) e `gabrielfoletto12` (administrador do repositório, um nível abaixo do dono; membro da organização, não dono). Quem tem escrita consegue, editando um workflow, ler os segredos: dê escrita só a quem precisa. **Não ative proteção de branch exigindo pull request na `main`** sem liberar o robô, porque ele grava o `estado.json` direto na `main`.
- **Endereços de retorno (OAuth) do TikTok e do Canva:** em 03/12/2026 o endereço novo foi **acrescentado** (sem remover o antigo) no app do TikTok (ambiente Sandbox, Login Kit → Redirect URI: `https://github.com/seraphim-tech-company/seraphim-publicador`) e no app "Seraphim Auto" do Canva (Outside Canva → Redirect URLs: `https://seraphim-tech-company.github.io/seraphim-publicador/canva/`), e o `REDIRECT` de `scripts/tiktok.py` e `scripts/canva_api.py` passou a usar o novo. Não remova os endereços antigos dos painéis sem necessidade. Ainda **não foi testada uma autorização real** com os endereços novos; o token do TikTok já está guardado em `tiktok_token.enc`, então só será preciso se alguém reautorizar. O app do TikTok em Produção é só rascunho (nunca foi enviado para revisão); tudo roda no Sandbox, onde só se posta como privado, e os campos Termos/Privacidade/Site do app ainda apontam para `github.com/pablloleviev/...`, que o GitHub redireciona.
- **Remotion:** a organização tem 3 membros, exatamente o limite gratuito. Se entrar mais gente, é preciso licença.
- **`README.md` da raiz está desatualizado** (diz "a cada 15 minutos"; hoje é um ciclo de ~50 min por hora). Vale atualizá-lo apontando para este arquivo.
- **Segurança do estado:** `estado.json` é escrito por vários jobs; o `git pull --rebase -X theirs` resolve a maioria dos conflitos, mas já deu trabalho. Não edite `estado.json` à mão com o publicador rodando.

---

## 10. Erros que cometi (e o que aprendi)

1. **26/10, segunda sem posts.** Segui "não enfileirar" literalmente e não avisei que o dia ficaria vazio. *Lição:* avise o efeito antes; pergunte quando a instrução tiver consequência; depois prepare o dia seguinte sem ele precisar pedir.
2. **28/10, fase 2 sem data de fim.** Reativei o planejador sem encerrar a fase; ele rodou indefinidamente e em 07/11 entrou sozinho na "fase 3 todo vapor" (10 vídeos + 5 carrosséis/dia). Resultado: volume demais, temas e visuais parecidos, vídeos repetidos. *Lição:* **toda ativação tem data de fim e fase final vazia** (regra 4).
3. **Vídeo do seminário (REST):** efeitos demais deixaram a voz baixa e abafada. Corrigido tirando efeitos, cortando a tosse e baixando a música ~26 dB. *Lição:* voz limpa primeiro.
4. **Formatos de edição que não editam** (11.1): o "mesmo padrãozinho" de 15/10 foi dado como resolvido sem confirmar que o motor usado pelo planejador realmente lia o campo. *Lição:* validar o efeito na imagem final, não só no JSON.
5. **Upload no Canva pelo shell** bloqueado (403). Perdi tempo; o atalho certo era link público do Drive.
6. **Estimativa de largura de texto** com fontes bloqueadas: usei +10% de folga para não estourar.
7. **Mapa de fluxo:** títulos de faixa cruzavam as linhas; movi para a margem esquerda e resolvi sobreposição de rótulos. *Lição:* renderize e olhe antes de entregar.
8. **Não reverifiquei os workflows desativados** (token inválido). Avisei o Pabllo. *Lição:* diga o que você não conseguiu confirmar.

---

## 11. Pontos fracos conhecidos e plano de correção

### 11.1 O motor `Estilo` ignora o "formato de edição" (causa provável da repetição visual)
O planejador sorteia `formato` (celular, terminal, vhs, hud, story, noticia, navegador, documentario, eletrico, noir) e grava em `historico.json` (`formato_edicao`) e no pedido. Mas o planejador manda `"motor": "estilo"`, e a composição `Estilo` (`motor/src/Estilo.tsx`) **não contém nenhuma referência a `formato`** (verificado por busca de texto em 03/12): ela só usa `personalidade`, `paleta`, `semente` e o estilo de legenda. Os 10 formatos só existem em `motor/src/Cortes.tsx`. Resultado: o que varia entre vídeos é paleta, personalidade e ordem das cenas; a "moldura" é a mesma. O histórico mostra o campo em rodízio, mas a imagem final não muda de verdade.
**Opções:** (a) fazer o planejador usar `"motor": "cortes"` em parte dos vídeos; (b) portar os formatos para o `Estilo`; (c) criar 3–4 **modelos de vídeo** realmente distintos (layout, moldura, transições, tipografia) com rodízio e proibição de repetir o mesmo na semana. **Recomendo (c), usando (b) como ponto de partida.** Valide sempre olhando quadros do vídeo final.

### 11.2 Repetição de assunto
O bloqueio atual é por título nos últimos 300 e instrução ao Gemini. Falta um bloqueio **por similaridade de tema** (palavras-chave ou embeddings, janela de uns 60 dias) antes de gerar. Vários vídeos de 08/11 eram variações do mesmo assunto.

### 11.3 Volume
Ele pediu "mais ritmo" e depois pausou por vídeos repetidos. Compromisso natural: **2–3 vídeos/dia + 2 carrosséis/dia**, com data de fim, e só subir se a qualidade se sustentar.

### 11.4 Outros
- Conteúdo AutoFlow depende de confirmação de funcionalidades pelo Pabllo (`autoflow.md`, "Funcionalidades confirmadas: nenhuma registrada").
- Peças com imagem estática de oficina (não filmagem real) foram o ponto mais fraco da grade de 26/10; filmar ou gerar essas cenas elevaria o nível.
- Prévia em celular real: nunca foi feita.
- Cena com "pessoas genéricas" de banco de imagem: só use se combinar com o assunto (a IA confere, mas confira você).

---

## 12. Decisões de ferramentas e custo (o que ele já decidiu)

- **Canva:** removido do fluxo automático (15/10); assinatura Pro mantida (17/10). Em 13/11 pesquisei substitutos de Canva/CapCut e entreguei relatório; **ele decidiu manter tudo como está e continuar pagando o Canva**. Não reabra sem ele pedir.
- **Voz:** Gemini (aprovada) > ElevenLabs > Edge > Kokoro.
- **Vídeo:** Remotion (grátis até 3 pessoas).
- **TikTok:** Buffer.
- **Hospedagem:** GitHub, organização `seraphim-tech-company` (repositório público, Actions e Pages grátis).
- **Meta:** API do Instagram com chave que vence (testar).

**Sobre "dependo só de você?"** (pergunta dele em 03/12): a lógica do projeto, as regras, os manuais, o estado e este arquivo vivem **no repositório**. Qualquer chat ou agente com acesso ao repositório pode continuar. O que **não** vive no repositório: os segredos (ficam nos Secrets do GitHub), a memória pessoal dele (fica na memória compartilhada do Claude), e a **permissão de operar o GitHub** (precisa de login/token válido).

---

## 13. Pendências abertas

1. Ele ainda não respondeu se quer corrigir a repetição (11.1–11.3) **antes** de religar.
2. Definir datas de início/fim e volume ao religar.
3. Vídeo do seminário (Drive): trocar permissão do link de **Editor** para **Leitor**.
4. Canva: autoplay de vídeo e compartilhamento do design com o Gabriel (itens abertos do brief do seminário).
5. Atualizar o `README.md` da raiz (desatualizado).
6. Reverificar quais workflows estão realmente desativados (Actions no GitHub).
7. Testar `IG_TOKEN` com `ig-teste.yml` antes de qualquer publicação.
8. Confirmar com ele quais funcionalidades do AutoFlow podem ser ditas (a lista está vazia).
9. (Feito em 03/12/2026) Endereços de retorno do TikTok e do Canva cadastrados e `REDIRECT` atualizado. Falta apenas testar uma autorização real, se um dia for preciso reautorizar.
10. (Feito em 03/12/2026) Segredo `TESTE_PAT` apagado; restam 12 segredos.

---

## 14. Comandos de checagem (cole e rode ao assumir)

```bash
git clone https://github.com/seraphim-tech-company/seraphim-publicador && cd seraphim-publicador
git log --oneline -10
python3 - <<'E'
import json, collections
e = json.load(open('estado.json'))
print(collections.Counter(v.get('status') for v in e['itens'].values()))
print(json.dumps(json.load(open('planejamento.json'))['fases'][-1], ensure_ascii=False, indent=1))
E
ls fila | wc -l ; ls pedidos revoz 2>/dev/null
cat publicacao.json marca.json
```
Resultado esperado em pausa: nenhum item `aguardando`/`agendado`; última fase com listas vazias; `pedidos/` e `revoz/` sem pendências.

---

## 15. Glossário

- **Fila:** pastas em `fila/`; cada uma é uma peça.
- **Pedido:** roteiro de vídeo em `pedidos/*.json` esperando render.
- **Voz reserva / revoz:** voz alternativa usada quando a cota do Gemini acabou; o vídeo é refeito depois.
- **Funil topo/meio/fundo:** atrair (IA/tecnologia) / nutrir com material por palavra-chave / vender o AutoFlow.
- **Palavra-chave:** palavra que a pessoa comenta para receber o material por direct.
- **Formato de edição:** "cara" do vídeo (celular, terminal, vhs…), ver 11.1.
- **Grade:** conjunto de peças de uma semana vistas como composição no feed.
- **Estilo / Cortes / SinalVivo / Relancamento:** composições Remotion.
- **Sera:** mascote da Seraphim.
- **Modo manual:** quando o Instagram automático falha (ou está em `"manual"`), o robô manda mídia e legenda prontas para o Pabllo postar pelo celular.

---

## 16. Limites desta passagem (o que eu não sei)

- O histórico de git é raso (começa em 07/11); os eventos de outubro vêm da memória do Pabllo e dos manuais.
- Não consigo ver o estado atual do GitHub (token inválido no meu ambiente): quais workflows estão ligados, status dos Secrets, validade da `IG_TOKEN`.
- Não sei quantos seguidores/engajamento a conta tem hoje.
- Detalhes pessoais do Pabllo e do negócio foram deliberadamente deixados de fora (o repositório é público).

Se algo aqui contradisser o código ou o Pabllo, **o código e o Pabllo vencem**. Corrija este arquivo e registre a data.
