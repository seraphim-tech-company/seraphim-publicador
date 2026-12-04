#!/usr/bin/env python3
"""Gera mapa-automacao.html (SVG em swimlanes + painel de detalhes) a partir das definições abaixo."""
import json, html
from pathlib import Path

OUT = Path(__file__).parent / "mapa-automacao.html"

# ---------- geometria ----------
COLS = [190 + 240 * i for i in range(7)]      # x da borda esquerda de cada coluna (c1..c7)
W, H = 212, 104                               # nó
GUT_L, GUT_R1, GUT_R2 = 165, 1866, 1890
CANVAS_W = 1920

def cx(c): return COLS[c - 1] + W / 2

# bandas: (id, título, subtítulo, y0, linhas)
BANDS = {}
y = 30
def band(bid, titulo, sub, rows, row_labels=None, extra=0):
    global y
    h = 40 + rows * H + (rows - 1) * 30 + 24 + extra
    BANDS[bid] = dict(titulo=titulo, sub=sub, y0=y, h=h, rows=rows, labels=row_labels or [])
    y += h + 20
    return BANDS[bid]

band("E", "1 · ENTRADAS", "o que alimenta tudo", 1)
band("P", "2 · PLANEJAMENTO", "todo dia às 07:15", 1)
band("D", "3 · PRODUÇÃO", "pedido vira peça pronta", 2, ["VÍDEO", "CARROSSEL\nCINEMA"])
band("F", "FILA", "pronto e aguardando", 0, extra=0)
BANDS["F"]["h"] = 84
y = BANDS["F"]["y0"] + 84 + 20
band("A", "4 · APROVAÇÃO", "de hora em hora", 2, ["", ""])
band("B", "5 · PUBLICAÇÃO", "só o que foi aprovado", 2, ["", ""])
band("G", "6 · DEPOIS DE PUBLICAR", "o ciclo se fecha", 2, ["", ""])
TOTAL_H = y + 10

def ny(bid, row=1):
    b = BANDS[bid]
    return b["y0"] + 40 + (row - 1) * (H + 30)

# ---------- nós ----------
# kind: humano | auto | ia | render | ext | dado
N = {}
def node(i, bid, col, row, kind, tag, title, lines, detail, files="", shape="box"):
    N[i] = dict(id=i, bid=bid, col=col, row=row, kind=kind, tag=tag, title=title, lines=lines,
                detail=detail, files=files, shape=shape,
                x=COLS[col - 1], y=ny(bid, row))

# ENTRADAS
node("E1", "E", 1, 1, "dado", "CONFIGURAÇÃO", "Regras de fase",
     ["planejamento.json:", "horários e volume por dia", "(vídeos e carrosséis)"],
     "Define quantos vídeos e carrosséis saem por dia e em que horários, por fase, e quantos dias à frente o planejador trabalha (3). A última fase, de 09/11, está vazia: é isso que mantém o planejador parado.",
     "planejamento.json")
node("E2", "E", 2, 1, "humano", "DIREÇÃO", "Referências do Pabllo",
     ["Links, prints e vídeos no", "chat ou no Drive (ref-*)", "só as aprovadas viram regra"],
     "O Pabllo manda referências de canal, vídeo ou perfil. Elas são registradas com o que copiar (técnica) e o que não copiar. Só o que ele aprova entra nos manuais.",
     "estilos/referencias/")
node("E3", "E", 3, 1, "humano", "DIREÇÃO", "Manuais de estilo",
     ["cortes.md, carrosseis.md,", "paletas e direção", "criativa (17/10)"],
     "Um manual por formato. O planejador lê cortes.md e carrosseis.md todos os dias antes de escrever: mudou uma regra, o conteúdo do dia seguinte já segue. Regras que dependem de código ficam no motor Remotion e no carrossel.py.",
     "estilos/cortes.md · estilos/carrosseis.md · estilos/direcao-criativa.md · estilos/paletas.json")
node("E4", "E", 4, 1, "dado", "MEMÓRIA", "Histórico",
     ["historico.json e imagens", "usadas: nunca repete tema,", "gancho nem imagem"],
     "Guarda título, formato, estrutura de cenas e funil de tudo que já foi feito, e as imagens já usadas. O planejador compara com os últimos 300 títulos e reveza formatos.",
     "historico.json · imagens_usadas/")
node("E5", "E", 5, 1, "humano", "MANUAL", "Semana montada à mão",
     ["Claude no VS Code gera as", "peças; enfileirar.py põe", "na fila (caminho paralelo)"],
     "Caminho manual: peças prontas entram direto na fila com data e hora, sem passar pelo planejador. Foi assim que as grades de semana (por exemplo 26/10) foram feitas.",
     "scripts/enfileirar.py · scripts/grade_*.py")

# PLANEJAMENTO
node("P1", "P", 1, 1, "auto", "AUTOMÁTICO", "Vê horários livres",
     ["planejar.yml (cron 07:15)", "olha 3 dias à frente e", "acha os slots sem post"],
     "Workflow agendado. Compara os horários da fase vigente com o que já existe na fila e separa quantos vídeos e carrosséis faltam em cada dia.",
     ".github/workflows/planejar.yml · scripts/planejar.py")
node("P2", "P", 2, 1, "ia", "GEMINI + GOOGLE", "Pesquisa ideias",
     ["12 ideias reais e recentes", "de tecnologia, IA e", "negócios, com a fonte"],
     "Pede ao Gemini, com busca no Google, 12 ideias de curiosidades e novidades (últimas semanas) para donos de pequenos negócios. Serve de inspiração para os roteiros.",
     "scripts/planejar.py · pesquisar_ideias()")
node("P3", "P", 3, 1, "ia", "GEMINI", "Escreve os roteiros",
     ["Lê os manuais; reveza", "formato, funil e visual;", "palavra-chave do material"],
     "Escreve roteiros de vídeo e textos de carrossel seguindo os manuais. Nos vídeos de meio de funil define uma palavra-chave e gera a página do material gratuito que o direct vai entregar.",
     "scripts/planejar.py · scripts/material.py · docs/m/")
node("P4", "P", 4, 1, "ia", "GEMINI", "Revisão crítica",
     ["2ª rodada por dia; valida", "cenas e estrutura e corta", "repetição de gancho"],
     "Cada dia passa por uma segunda rodada de revisão antes de virar vídeo. validar_video recusa roteiro fora do padrão ou parecido com os últimos.",
     "scripts/planejar.py · validar_video()")
node("P5", "P", 5, 1, "auto", "AUTOMÁTICO", "Separa por tipo",
     ["Vídeo → pedidos/*.json", "Carrossel → renderiza", "direto em fila/"],
     "Cada roteiro de vídeo vira um arquivo em pedidos/. Cada carrossel é renderizado na hora pelo motor de carrossel e já cai na fila.",
     "pedidos/ · fila/")
node("P6", "P", 6, 1, "auto", "AUTOMÁTICO", "Dispara a produção",
     ["Commita fila, pedidos e", "histórico e chama o", "workflow Gerar vídeos"],
     "Último passo do planejador: grava tudo no repositório e, se houver pedidos, aciona gerar-video.yml.",
     ".github/workflows/planejar.yml")
node("P7", "P", 7, 1, "render", "RENDER", "Capas e prévia do feed",
     ["capas_fila.py (1080×1920);", "feed.py; às segundas manda", "a prévia ao Telegram"],
     "Gera a capa de cada vídeo que ainda não tem e monta a grade do Instagram com os posts agendados dos próximos 7 dias.",
     "scripts/capas_fila.py · scripts/feed.py · feed/")

# PRODUÇÃO · linha 1 (vídeo)
node("V1", "D", 1, 1, "auto", "GERAR VÍDEOS", "Lê pedidos/*.json",
     ["gerar_videos.py: um vídeo", "por roteiro, com horário", "(quando) definido"],
     "Roda no GitHub Actions e processa cada pedido. Ao terminar, grava na fila e chama o publicador.",
     ".github/workflows/gerar-video.yml · scripts/gerar_videos.py")
node("V2", "D", 2, 1, "ia", "VOZ", "Narração",
     ["ElevenLabs ou Gemini; se", "falhar, cai para a voz", "grátis (Edge)"],
     "A melhor voz com chave disponível. Se a cota acabar, usa a voz reserva e o vídeo é marcado para ser refeito depois. Kokoro existe como opção de teste.",
     "scripts/fazer_video.py · voz_elevenlabs/voz_gemini/voz_edge")
node("V3", "D", 3, 1, "ia", "ÁUDIO", "Tempo das palavras",
     ["faster-whisper alinha cada", "palavra; tratamento de", "áudio da narração"],
     "Descobre quando cada palavra é falada para sincronizar texto, cortes e legenda; depois limpa o áudio da voz.",
     "scripts/fazer_video.py · alinhar() · tratar_audio()")
node("V4", "D", 4, 1, "render", "ÁUDIO", "Trilha por clima",
     ["trilha.py monta trechos", "(tensão, emoção, energia)", "e abaixa quando há fala"],
     "Monta a trilha por trechos que seguem o clima de cada cena, com crossfade e sidechain (a música abaixa sozinha quando a voz fala).",
     "scripts/trilha.py · musica/")
node("V5", "D", 5, 1, "render", "REMOTION", "Edição do vídeo",
     ["Motores Cortes, Estilo e", "Relançamento; cenas e", "legenda; 1080×1920"],
     "O motor Remotion (React) renderiza o vídeo com cenas, tipografia, animações e legenda sincronizada. H.264 com CRF 19.",
     "motor/src/ (Cortes, Estilo, Relancamento, SinalVivo) · npx remotion render")
node("V6", "D", 6, 1, "render", "ACABAMENTO", "Entrega e capa",
     ["entrega.py: BT.709, H.264", "capa do 1º quadro e", "versão TikTok com capa"],
     "Ajusta cor e codificação para as redes não degradarem o vídeo, tira a capa e gera a versão do TikTok com a capa no primeiro quadro.",
     "scripts/entrega.py · scripts/capa_no_video.py")
node("R1", "D", 7, 1, "ia", "REFAZER VOZ", "Voz reserva volta",
     ["Saiu com voz reserva?", "revoz.yml 05:40 refaz com", "Gemini e troca o vídeo"],
     "Os vídeos com voz reserva ficam listados em revoz/. Todo dia, logo depois de a cota do Gemini renovar, a rotina refaz primeiro os que saem antes e para quando a cota acaba. O publicador espera a versão nova se faltar mais de 10 horas.",
     ".github/workflows/revoz.yml · scripts/revoz.py · revoz/")
# PRODUÇÃO · linha 2 (carrossel + cinema)
node("C1", "D", 1, 2, "render", "CARROSSEL", "Layout",
     ["carrossel.py / estilo_ref:", "capa, pílulas, card,", "WhatsApp, passos, CTA"],
     "Escolhe entre os tipos de slide do padrão aprovado (capa com foto ou objeto, lista numerada, card de produto, conversa de WhatsApp, comparação, passos, citação, perfil com CTA) e alterna escuros e claros.",
     "scripts/carrossel.py · scripts/estilo_ref.py · estilos/carrosseis.md")
node("C2", "D", 2, 2, "ext", "INGREDIENTES", "Imagens e ícones",
     ["Pexels, Pixabay, imagem", "do Gemini, ícones Lucide;", "registra o que já usou"],
     "Busca foto real, gera imagem quando precisa e usa ícones locais. Toda imagem usada é registrada para não repetir.",
     "scripts/ingredientes.py · carrossel/icones · carrossel/sera")
node("C3", "D", 3, 2, "render", "PLAYWRIGHT", "Render dos slides",
     ["HTML/CSS com fontes locais", "→ JPG 1080×1350; Sera e", "Pabllo recortados"],
     "O slide é uma página HTML renderizada pelo Chromium (Playwright) e exportada em JPG. É aqui que o Canva foi substituído em 15/10.",
     "scripts/estilo_ref.py · carrossel/fontes · assets/pessoas")
node("C4", "D", 4, 2, "render", "TIKTOK", "Versão 9:16",
     ["Subpasta tiktok/ com os", "mesmos slides em 9:16", "para o post de fotos"],
     "Cada carrossel sai também em formato vertical para o TikTok.",
     "fila/<peça>/tiktok/")
node("CN", "D", 5, 2, "auto", "CINEMA", "Gravação do Pabllo",
     ["Vídeo no Drive; a cada 15 min", "fazer_gravacao.py: legenda,", "cenário e edição da marca"],
     "O Pabllo grava no celular e envia ao Drive. A rotina olha a pasta a cada 15 minutos, transcreve, aplica cenário, legenda e a edição da marca e deixa na fila.",
     ".github/workflows/cinema.yml · scripts/fazer_gravacao.py · scripts/buscar_drive.py")

# FILA (barra)
FILA = dict(x=COLS[0], y=BANDS["F"]["y0"] + 14, w=COLS[6] + W - COLS[0], h=56)

# APROVAÇÃO
node("Q1", "A", 1, 1, "auto", "AUTOMÁTICO", "Ciclo do publicador",
     ["Começa no minuto :05, ouve", "o Telegram por ~50 min e", "chama o próximo ciclo"],
     "Cada execução puxa o repositório, confere respostas do Telegram a cada ~25 s e repete até 50 minutos. Antes de terminar aciona a próxima, para nunca ficar sem ninguém ouvindo.",
     ".github/workflows/publicar.yml · scripts/publicar.py")
node("Q2", "A", 2, 1, "auto", "AUTOMÁTICO", "Escolhe o que enviar",
     ["Peça sem estado a até 26 h", "do horário; espera a versão", "melhor se faltar > 10 h"],
     "Percorre fila/ e envia para aprovação cada peça que ainda não tem estado e cujo horário está a até 26 horas. Se uma versão melhor (voz refeita) está a caminho e o post está longe, espera.",
     "scripts/publicar.py · enviar_para_aprovacao()")
node("Q3", "A", 3, 1, "ext", "TELEGRAM", "Pedido de aprovação",
     ["Manda vídeo ou fotos, a", "legenda e o destino, com", "✅ Publicar e ❌ Pular"],
     "O bot envia a peça, a hora de saída, a legenda e para onde vai (Instagram e TikTok). Nada sai sem o toque do Pabllo.",
     "TELEGRAM_TOKEN · TELEGRAM_CHAT_ID")
node("Q4", "A", 4, 1, "humano", "PABLLO", "Decide",
     ["cada peça", ""], "Decisão individual por peça. Aprovar uma não aprova outra.", "", shape="diamond")
node("Q5", "A", 5, 1, "dado", "AGENDADO", "✅ Fica agendada",
     ["status agendado; sai no", "horário definido (quando)", "em Brasília"],
     "Depois do ✅ a peça só espera o horário. Se o horário já passou, o publicador manda na próxima rodada.",
     "estado.json")
node("Q6", "A", 4, 2, "dado", "PULADO", "❌ Pulada",
     ["status pulado; não volta", "a ser enviada"],
     "A peça fica parada na fila e não é reenviada.", "estado.json")
node("Q7", "A", 3, 2, "dado", "SEM RESPOSTA", "Silêncio = nada",
     ["fica aguardando; o sistema", "nunca publica sozinho"],
     "Sem toque em ✅, nada é publicado. É a trava principal do sistema.", "estado.json")
node("ST", "A", 1, 2, "humano", "STORIES", "Stories, um a um",
     ["Prévia 14 h antes, ✅ por", "peça. Simples saem sozinhos;", "interativos: você posta"],
     "Stories têm fluxo próprio: aprovação individual, e se o horário passou pede nova confirmação. Os com enquete, quiz ou pergunta nunca saem sozinhos: o Pabllo recebe a arte, o texto do adesivo e posta no app.",
     "scripts/stories.py · scripts/stories_fluxo.py · stories/plano.json")

# PUBLICAÇÃO
node("B1", "B", 1, 1, "auto", "NO HORÁRIO", "Chegou a hora",
     ["Peça agendada com horário", "vencido entra na rodada", "de publicação"],
     "A cada volta do ciclo, as peças agendadas cujo horário venceu são publicadas.",
     "scripts/publicar.py · publicar_item()")
node("B2", "B", 2, 1, "auto", "PROTEÇÃO", "Anti-duplicado",
     ["Compara a legenda com o", "que já está no Instagram", "e não publica de novo"],
     "Se uma rodada anterior publicou e não salvou o estado, a legenda já existe no perfil: a peça é marcada como publicada e nada se repete, nem no TikTok.",
     "scripts/publicar.py · ja_no_instagram()")
node("B3", "B", 3, 1, "ext", "INSTAGRAM", "API do Instagram",
     ["Cria o contêiner de Reels", "ou carrossel, publica e", "guarda o ig_id"],
     "Publica pela API do Instagram. Se falhar (por exemplo, chave vencida), não trava o resto: avisa no Telegram e passa para o modo manual.",
     "IG_USER_ID · IG_TOKEN")
node("B4", "B", 4, 1, "ext", "TIKTOK", "Via Buffer",
     ["Vídeo ou fotos 9:16 com", "legenda própria; a API do", "TikTok é a reserva"],
     "O Buffer publica no TikTok com legenda e hashtags. Carrossel vira post de fotos. Quando há palavra-chave, a legenda manda comentar no Instagram.",
     "BUFFER_TOKEN · scripts/buffer.py · scripts/tiktok.py")
node("B5", "B", 5, 1, "dado", "REGISTRO", "Estado e aviso",
     ["estado.json vira publicado,", "commit automático e aviso", "no Telegram"],
     "Grava status, ig_id e horário, faz commit “estado: atualização automática” e remove os botões da mensagem.",
     "estado.json · publicar_log.txt")
node("B6", "B", 2, 2, "humano", "EXCEÇÃO", "Instagram falhou",
     ["Avisa no Telegram e passa", "para postagem manual;", "o TikTok segue"],
     "Quando o Instagram automático falha, o sistema avisa e entrega a peça para o Pabllo postar. O TikTok não é bloqueado.",
     "scripts/publicar.py · instagram_manual()")

# DEPOIS
node("G1", "G", 3, 1, "ext", "COMENTÁRIOS", "Palavra-chave",
     ["A cada 60 s procura a", "palavra nos comentários", "dos posts ativos"],
     "Roda dentro do ciclo do publicador. Posts com palavra_chave no item.json são monitorados.",
     "scripts/comentarios.py")
node("G2", "G", 4, 1, "ext", "INSTAGRAM", "Direct e resposta",
     ["Private Reply com o link", "do material e resposta", "pública; 1 vez por pessoa"],
     "Resposta privada oficial (até 7 dias após o comentário) com o link do material, mais um “Te mandei no direct!” público.",
     "IG_TOKEN (permissões de comentários e mensagens)")
node("G3", "G", 4, 2, "render", "GITHUB PAGES", "Material gratuito",
     ["Página em docs/m/<slug>/", "criada pelo planejador", "e entregue no direct"],
     "O material (checklist, guia) é uma página estática publicada pelo GitHub Pages.",
     "scripts/material.py · docs/m/")
node("G5", "G", 5, 1, "dado", "REALIMENTA", "Histórico do dia",
     ["O que saiu entra em", "historico.json e define o", "que não repetir amanhã"],
     "Fecha o ciclo: o que foi publicado alimenta a memória do planejador.",
     "historico.json")
node("G4", "G", 7, 2, "auto", "SOB DEMANDA", "Backup do Instagram",
     ["ig_backup.py salva mídia,", "legenda, data e métricas", "(acionado à mão)"],
     "Cópia de tudo que está no perfil, antes de mudanças grandes. Não apaga nada.",
     "scripts/ig_backup.py · backup/instagram/")

# ---------- arestas ----------
def right(i):  n = N[i]; return (n["x"] + W, n["y"] + H / 2)
def left(i):   n = N[i]; return (n["x"], n["y"] + H / 2)
def bottom(i): n = N[i]; return (n["x"] + W / 2, n["y"] + H)
def top(i):    n = N[i]; return (n["x"] + W / 2, n["y"])

EDGES = []
def edge(pts, label=None, dashed=False, arrow=True, lab_at=None):
    EDGES.append(dict(pts=pts, label=label, dashed=dashed, arrow=arrow, lab_at=lab_at))

def hchain(a, b, label=None, dashed=False):
    edge([right(a), left(b)], label, dashed)

def vdrop(a, b, label=None, dashed=False):
    edge([bottom(a), top(b)], label, dashed)

# entradas
hchain("E2", "E3", None, True)
vdrop("E1", "P1"); vdrop("E3", "P3"); vdrop("E4", "P4")
# planejamento
for a, b in [("P1", "P2"), ("P2", "P3"), ("P3", "P4"), ("P4", "P5"), ("P5", "P6"), ("P6", "P7")]:
    hchain(a, b)
# planejamento -> produção (barramento pela lateral esquerda)
ybus = BANDS["P"]["y0"] + BANDS["P"]["h"] + 10
edge([bottom("P6"), (cx(6), ybus), (GUT_L, ybus), (GUT_L, left("V1")[1]), left("V1")], "pedidos")
edge([(GUT_L, left("V1")[1]), (GUT_L, left("C1")[1]), left("C1")], None)
# vídeo
for a, b in [("V1", "V2"), ("V2", "V3"), ("V3", "V4"), ("V4", "V5"), ("V5", "V6")]:
    hchain(a, b)
hchain("V6", "R1", None, True)
# carrossel
for a, b in [("C1", "C2"), ("C2", "C3"), ("C3", "C4")]:
    hchain(a, b)
# produção -> fila
fy = FILA["y"]
for a in ["V6", "C4", "CN"]:
    edge([bottom(a), (bottom(a)[0], fy)], None)
edge([bottom("R1"), (bottom("R1")[0], fy)], "troca o vídeo", True)
for a in ["C1", "C2", "C3"]:
    pass
# C1..C3 não descem direto (a cadeia segue até C4); só C4 e CN entregam
# semana manual -> fila (calha direita)
edge([right("E5"), (GUT_R1, right("E5")[1]), (GUT_R1, fy + FILA["h"] / 2), (FILA["x"] + FILA["w"], fy + FILA["h"] / 2)], "entra direto", lab_at=(1614, right("E5")[1]))
# fila -> aprovação
edge([(cx(1), fy + FILA["h"]), top("Q1")], None)
# aprovação
for a, b in [("Q1", "Q2"), ("Q2", "Q3")]:
    hchain(a, b)
edge([right("Q3"), (N["Q4"]["x"], N["Q4"]["y"] + H / 2)], None)
edge([(N["Q4"]["x"] + W, N["Q4"]["y"] + H / 2), left("Q5")], "✅")
midgap = ny("A", 1) + H + 15
edge([(cx(4), N["Q4"]["y"] + H), top("Q6")], None)
edge([(cx(4), midgap), (cx(3), midgap), top("Q7")], "sem resposta", True)
edge([bottom("Q1"), top("ST")], None, True)   # stories (fluxo à parte)
# aprovação -> publicação (calha esquerda)
ybus2 = BANDS["A"]["y0"] + BANDS["A"]["h"] + 10
edge([bottom("Q5"), (cx(5), ybus2), (GUT_L, ybus2), (GUT_L, left("B1")[1]), left("B1")], "no horário")
# publicação
for a, b in [("B1", "B2"), ("B2", "B3"), ("B3", "B4"), ("B4", "B5")]:
    hchain(a, b)
midgap_b = ny("B", 1) + H + 15
edge([(cx(3), N["B3"]["y"] + H), (cx(3), midgap_b), (cx(2), midgap_b), top("B6")], "falhou", True)
# depois
vdrop("B3", "G1", "posts ativos")
hchain("G1", "G2")
vdrop("G2", "G3")
vdrop("B5", "G5", "o que saiu")
# realimenta -> histórico (calha direita, por cima da banda de entradas)
e4top = (cx(4), N["E4"]["y"])
yloop = 12
edge([right("G5"), (GUT_R2, right("G5")[1]), (GUT_R2, yloop), (cx(4), yloop), e4top], "memória do dia seguinte", True, lab_at=(1500, yloop))

# ---------- renderização SVG ----------
def esc(s): return html.escape(s, quote=True)

def svg_node(n):
    k = n["kind"]
    x, y_ = n["x"], n["y"]
    if n["shape"] == "diamond":
        cxn, cyn = x + W / 2, y_ + H / 2
        pts = f"{cxn},{y_} {x + W},{cyn} {cxn},{y_ + H} {x},{cyn}"
        return (f'<g class="node k-{k}" tabindex="0" role="button" data-id="{n["id"]}" aria-label="{esc(n["title"])}">'
                f'<polygon points="{pts}" class="box"/>'
                f'<text x="{cxn}" y="{cyn - 6}" text-anchor="middle" class="tag">{esc(n["tag"])}</text>'
                f'<text x="{cxn}" y="{cyn + 16}" text-anchor="middle" class="title">{esc(n["title"])}</text></g>')
    out = [f'<g class="node k-{k}" tabindex="0" role="button" data-id="{n["id"]}" aria-label="{esc(n["title"])}">',
           f'<rect x="{x}" y="{y_}" width="{W}" height="{H}" rx="10" class="box"/>',
           f'<text x="{x + 14}" y="{y_ + 21}" class="tag">{esc(n["tag"])}</text>',
           f'<text x="{x + 14}" y="{y_ + 42}" class="title">{esc(n["title"])}</text>']
    for i, ln in enumerate(n["lines"]):
        if ln:
            out.append(f'<text x="{x + 14}" y="{y_ + 62 + i * 15}" class="sub">{esc(ln)}</text>')
    out.append("</g>")
    return "".join(out)

def path_d(pts, r=8):
    # polilinha ortogonal com cantos arredondados
    d = [f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"]
    for i in range(1, len(pts) - 1):
        (x0, y0), (x1, y1), (x2, y2) = pts[i - 1], pts[i], pts[i + 1]
        import math
        l1 = math.hypot(x1 - x0, y1 - y0); l2 = math.hypot(x2 - x1, y2 - y1)
        rr = min(r, l1 / 2, l2 / 2)
        ax, ay = x1 - (x1 - x0) / l1 * rr, y1 - (y1 - y0) / l1 * rr
        bx, by = x1 + (x2 - x1) / l2 * rr, y1 + (y2 - y1) / l2 * rr
        d.append(f"L{ax:.1f},{ay:.1f} Q{x1:.1f},{y1:.1f} {bx:.1f},{by:.1f}")
    d.append(f"L{pts[-1][0]:.1f},{pts[-1][1]:.1f}")
    return " ".join(d)

def label_pos(pts):
    # meio do segmento mais longo
    best = None
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        L = abs(x1 - x0) + abs(y1 - y0)
        if best is None or L > best[0]:
            best = (L, (x0 + x1) / 2, (y0 + y1) / 2, abs(y1 - y0) > abs(x1 - x0))
    return best[1], best[2], best[3]

svg = []
svg.append(f'<svg id="mapa" viewBox="0 0 {CANVAS_W} {TOTAL_H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Mapa de fluxo da automação Seraphim">')
svg.append('<defs><marker id="seta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M1,1 L9,5 L1,9 Z" class="setaf"/></marker></defs>')
for bid, b in BANDS.items():
    svg.append(f'<rect x="8" y="{b["y0"]}" width="{CANVAS_W - 16}" height="{b["h"]}" rx="16" class="band"/>')
    svg.append(f'<text x="22" y="{b["y0"] + 28}" class="bandt">{esc(b["titulo"])}</text>')
    svg.append(f'<text x="22" y="{b["y0"] + 46}" class="bands">{esc(b["sub"])}</text>')
    for r, lab in enumerate(b["labels"], 1):
        for j, part in enumerate(lab.split("\n")):
            if part:
                svg.append(f'<text x="22" y="{ny(bid, r) + H / 2 - 4 + j * 14}" class="rowl">{esc(part)}</text>')
# barra da fila
svg.append(f'<g class="node k-dado fila" tabindex="0" role="button" data-id="FILA"><rect x="{FILA["x"]}" y="{FILA["y"]}" width="{FILA["w"]}" height="{FILA["h"]}" rx="10" class="box"/>'
           f'<text x="{FILA["x"] + 16}" y="{FILA["y"] + 24}" class="tag">FILA · UMA PASTA POR PEÇA</text>'
           f'<text x="{FILA["x"] + 16}" y="{FILA["y"] + 44}" class="mono">fila/AAAA-MM-DD_HHMM_nome/  →  item.json (tipo, legenda, quando) + video.mp4 ou slide-01.jpg…</text></g>')
for e in EDGES:
    d = path_d(e["pts"])
    cls = "edge dashed" if e["dashed"] else "edge"
    svg.append(f'<path d="{d}" class="{cls}"' + (' marker-end="url(#seta)"' if e["arrow"] else "") + "/>")
for e in EDGES:
    if e["label"]:
        lx, ly, vert = (e["lab_at"] + (False,)) if e.get("lab_at") else label_pos(e["pts"])
        w = len(e["label"]) * 6.4 + 12
        svg.append(f'<g class="elab"><rect x="{lx - w / 2:.1f}" y="{ly - 9:.1f}" width="{w:.1f}" height="17" rx="8" class="elabbg"/>'
                   f'<text x="{lx:.1f}" y="{ly + 4:.1f}" text-anchor="middle">{esc(e["label"])}</text></g>')
for n in N.values():
    svg.append(svg_node(n))
svg.append("</svg>")
SVG = "\n".join(svg)

DETAILS = {i: dict(title=n["title"], tag=n["tag"], kind=n["kind"], text=n["detail"], files=n["files"]) for i, n in N.items()}
DETAILS["FILA"] = dict(title="Fila de publicação", tag="FILA", kind="dado",
                       text="Cada peça é uma pasta em fila/ com item.json (tipo, legenda, horário) e a mídia. O estado de cada uma (aguardando, agendado, publicado, pulado, cancelado) fica em estado.json. Hoje não há nenhuma peça pendente.",
                       files="fila/ · estado.json")

tpl = Path(__file__).with_name("modelo.html").read_text(encoding="utf-8")
out = tpl.replace("{{SVG}}", SVG).replace("{{DETAILS}}", json.dumps(DETAILS, ensure_ascii=False)).replace("{{HEIGHT}}", str(TOTAL_H)).replace("{{COUNT}}", str(len(N) + 1))
OUT.write_text(out, encoding="utf-8")
print("ok", OUT, "altura", TOTAL_H, "nós", len(N), "arestas", len(EDGES))
