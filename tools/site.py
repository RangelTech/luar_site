"""Gera o site institucional da LUAR (páginas comerciais) em public/. Sem dependências.

Uso: python tools/site.py   (depois, python tools/build.py gera as páginas legais)
Direção de arte: "Noite". Azul-noite #0A1733, lua #75C8F2. Topo escuro, corpo claro, rodapé escuro.
Ícones Lucide embutidos (sprite), sem emoji. Produto em pré-lançamento: CTAs levam à lista de espera.
"""

from __future__ import annotations

import html
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
WA = "5562999671998"
WA_TXT = "+55 62 99967-1998"
EMAIL = "comercial@rangeltech.net"
SITE = "https://luar.rangeltech.net"
SUPORTE = "Suporte com pessoas, por WhatsApp e e-mail, de segunda a sexta, das 9h às 18h"
VERSAO_CSS = "6"


def wa(msg: str) -> str:
    return f"https://wa.me/{WA}?text={quote(msg)}"


ESPERA = wa("Olá! Quero entrar na lista de espera da LUAR.")
DEMO = wa("Olá! Quero agendar uma demonstração da LUAR.")

ICONES = {
    "seta": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    "externo": '<path d="M7 7h10v10"/><path d="M7 17 17 7"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "menu": '<line x1="4" x2="20" y1="7" y2="7"/><line x1="4" x2="20" y1="12" y2="12"/><line x1="4" x2="20" y1="17" y2="17"/>',
    "inbox": '<polyline points="22 12 16 12 14 15 10 15 8 12 2 12"/><path d="M5.45 5.11 2 12v6a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-6l-3.45-6.89A2 2 0 0 0 16.76 4H7.24a2 2 0 0 0-1.79 1.11z"/>',
    "bot": '<path d="M12 8V4H8"/><rect width="16" height="12" x="4" y="8" rx="2"/><path d="M2 14h2"/><path d="M20 14h2"/><path d="M15 13v2"/><path d="M9 13v2"/>',
    "colunas": '<rect width="18" height="18" x="3" y="3" rx="2"/><path d="M9 3v18"/><path d="M15 3v18"/>',
    "relogio": '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
    "camadas": '<path d="m12 2 10 5-10 5L2 7Z"/><path d="m2 17 10 5 10-5"/><path d="m2 12 10 5 10-5"/>',
    "monitor": '<rect width="20" height="14" x="2" y="3" rx="2"/><line x1="8" x2="16" y1="21" y2="21"/><line x1="12" x2="12" y1="17" y2="21"/>',
    "escudo": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
    "lua": '<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>',
    "brilho": '<path d="M9.94 14.06 8.5 20l-1.44-5.94L1 12.5l6.06-1.44L8.5 5l1.44 6.06L16 12.5z"/><path d="M19 2v5"/><path d="M21.5 4.5h-5"/>',
    "plug": '<path d="M12 22v-5"/><path d="M9 8V2"/><path d="M15 8V2"/><path d="M18 8v5a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4V8Z"/>',
    "livro": '<path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1 0-5H20"/>',
    "chat": '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
    "video": '<path d="m16 13 5.22 3.48a.5.5 0 0 0 .78-.42V7.94a.5.5 0 0 0-.76-.43L16 10.5"/><rect x="2" y="6" width="14" height="12" rx="2"/>',
    "globo": '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
    "email": '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
    "talher": '<path d="M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2"/><path d="M7 2v20"/><path d="M21 15V2a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2h3Zm0 0v7"/>',
    "saude": '<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
    "pasta": '<path d="M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"/>',
    "casa": '<path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/>',
    "loja": '<path d="M2 7h20l-2-5H4Z"/><path d="M4 7v13a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7"/><path d="M9 22v-6h6v6"/>',
    "carro": '<path d="M19 17h2c.6 0 1-.4 1-1v-3c0-.9-.7-1.7-1.5-1.9C18.7 10.6 16 10 16 10s-1.3-1.4-2.2-2.3c-.5-.4-1.1-.7-1.8-.7H5c-.6 0-1.1.4-1.4.9l-1.4 2.9A3.7 3.7 0 0 0 2 12v4c0 .6.4 1 1 1h2"/><circle cx="7" cy="17" r="2"/><path d="M9 17h6"/><circle cx="17" cy="17" r="2"/>',
}


def ic(nome: str, cls: str = "ic") -> str:
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{nome}"/></svg>'


SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + "".join(
    f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in ICONES.items()) + "</svg>"

# ---------------------------------------------------------------- dados (espelha rt_plans.yml)
FASES = {
    "nova": '<circle cx="16" cy="16" r="13" fill="none" stroke="#75C8F2" stroke-width="2"/>',
    "crescente": '<circle cx="16" cy="16" r="14" fill="#75C8F2"/><circle cx="24" cy="12" r="12" fill="var(--fase-fundo)"/>',
    "quarto": '<path d="M16 2a14 14 0 0 1 0 28z" fill="#75C8F2"/><circle cx="16" cy="16" r="13.5" fill="none" stroke="#75C8F2" stroke-width="1.5"/>',
    "cheia": '<circle cx="16" cy="16" r="14" fill="#75C8F2"/>',
    "eclipse": '<circle cx="16" cy="16" r="14" fill="#75C8F2"/><circle cx="19" cy="14" r="10" fill="#0A1733"/>',
}

PLANOS = [
    dict(k="nova", nome="Nova", preco="197", p="Para começar a atender com IA num canal.",
         itens=["1 canal conectado", "1 agente com skills", "Filas e Kanban", "Espaço de trabalho mínimo", "Suporte com pessoas"]),
    dict(k="crescente", nome="Crescente", preco="397", p="Atendimento completo, em todos os canais.",
         itens=["Todos os canais (oficiais e não oficiais)", "Agentes por skills, com arquivos", "Repasse entre IA e pessoa", "Espaço de trabalho restrito", "Seus computadores conectados"]),
    dict(k="quarto", nome="Quarto", preco="597", p="Seu próprio servidor, só da sua empresa.",
         itens=["Tudo do Crescente", "Servidor próprio com IP público", "O agente cria e publica sites e sistemas", "Suporte com pessoas"]),
    dict(k="cheia", nome="Cheia", preco="797", p="Servidor próprio e a IA mais flexível.",
         itens=["Tudo do Quarto", "Modelo próprio de baixa restrição de recusa", "Limites por janela de uso", "Suporte com pessoas"], destaque=True),
    dict(k="eclipse", nome="Eclipse", preco="997", p="Tudo, inclusive vídeo, imagem e voz.",
         itens=["Tudo da Cheia", "Estúdio de vídeo, imagem e voz", "Avatar com a sua própria imagem", "Suporte prioritário"]),
]

PEDIDOS = [
    ("Conecte no sistema da minha empresa e crie um painel de vendas por região e por vendedor.", "O agente usa a credencial do seu banco, monta o painel e publica no espaço da empresa."),
    ("Crie um site para a minha empresa no domínio minhaempresa.com.br.", "O site é criado, publicado no seu espaço de trabalho e você recebe o passo a passo do domínio."),
    ("Suba um sistema simples de cadastro de clientes.", "Formulário, lista, busca e login, no ar, sem você comprar hospedagem."),
    ("Na Área de Trabalho tem uma planilha. Tire a coluna S e crie a coluna Valor Total no final.", "O agente edita o arquivo no próprio computador. O arquivo não sai de lá; só texto trafega."),
    ("Todo dia às 8h, me mande o resumo das vendas de ontem.", "Tarefa agendada: o resultado aparece no seu chat no horário."),
    ("Responda os clientes do Instagram sobre o cardápio e passe para uma pessoa se pedirem desconto.", "Atendimento com repasse: a IA resume a conversa e a pessoa continua de onde parou."),
]

RECURSOS = [
    ("inbox", "Vários canais, uma caixa", "WhatsApp, Instagram, Facebook, TikTok, e-mail e site, com conexão oficial ou não oficial."),
    ("bot", "Agentes por skills", "Cada empresa ensina o que o agente sabe, com texto e arquivos. Um agente usa uma ou várias skills."),
    ("colunas", "Filas e Kanban", "Conversas organizadas por assunto e negócios em quadro, lado a lado."),
    ("relogio", "Tarefas agendadas", "O agente executa sozinho no horário e o resultado aparece no seu chat."),
    ("camadas", "Espaço de trabalho", "Um ambiente só da sua empresa, onde o agente trabalha e publica."),
    ("monitor", "Seus computadores", "Conecte seus computadores, até um antigo, e o agente trabalha neles, com o arquivo no seu computador."),
    ("escudo", "Controle e auditoria", "Aprovação de ações sensíveis, histórico de tudo e permissões por pessoa."),
    ("lua", "Sr Moon", "O assistente do dono, com todo o poder dentro da sua empresa, no chat."),
]

SEGMENTOS = [
    ("talher", "Restaurantes e delivery", "Cardápio, pedidos e horários respondidos na hora, com repasse para a equipe."),
    ("saude", "Clínicas e consultórios", "Agendamento, confirmação e lembretes sem ocupar a recepção."),
    ("pasta", "Escritórios e contabilidade", "Documentos recebidos, organizados e respondidos com o contexto do cliente."),
    ("casa", "Imobiliárias", "Leads de todos os portais atendidos e qualificados antes do corretor."),
    ("loja", "Lojas e e-commerce", "Dúvidas de produto, status de pedido e troca, em todos os canais."),
    ("carro", "Autopeças e oficinas", "Orçamentos, disponibilidade de peças e agenda de serviço."),
]

FAQ = [
    ("Quando a LUAR estará disponível?", "Estamos na reta final do lançamento. Quem entra na lista de espera é avisado primeiro e tem condição de lançamento."),
    ("Preciso entender de tecnologia?", "Não. Você escreve o que quer no chat, em português, e a LUAR faz. Nós conectamos seus canais e ajudamos a ensinar seus agentes."),
    ("Os dados da minha empresa ficam separados das outras?", "Sim. Cada empresa tem o seu ambiente, e uma empresa nunca acessa os dados de outra."),
    ("E se a IA errar?", "Ações sensíveis pedem a sua aprovação, tudo fica registrado no histórico e uma pessoa da sua equipe pode assumir a conversa a qualquer momento."),
    ("Posso falar com uma pessoa?", f"Sim. {SUPORTE}."),
    ("Como cancelo?", "Quando quiser. Ao cancelar você exporta os seus dados em até 30 dias."),
]

# ---------------------------------------------------------------- estilo
CSS = """
:root{--noite:#0a1733;--noite2:#0f2147;--lua:#75c8f2;--azul:#1d6fa3;--azul-forte:#165a86;--tinta:#0a1733;--texto:#1c2b47;--suave:#55647d;--apagado:#8592a8;--linha:#e3e9f0;--claro:#f5f8fb;--branco:#fff;--raio:16px;--sombra:0 1px 2px rgba(10,23,51,.04),0 8px 24px rgba(10,23,51,.07);--fase-fundo:#fff}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth;scroll-padding-top:88px;-webkit-text-size-adjust:100%}
body{background:var(--branco);color:var(--texto);font:16px/1.6 "Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}img{display:block;max-width:100%;height:auto}ul,ol{list-style:none}
.ic{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.75;stroke-linecap:round;stroke-linejoin:round;flex-shrink:0}.ic-p{width:16px;height:16px}
.w{max-width:1200px;margin:0 auto;padding:0 32px}
/* aviso */
.aviso{background:var(--noite);color:#c9d6ea;font-size:14px;text-align:center;padding:10px 16px;border-bottom:1px solid rgba(255,255,255,.08)}
.aviso b{color:var(--lua);font-weight:600}.aviso a{color:#fff;text-decoration:underline;text-underline-offset:3px;margin-left:8px}
/* topo */
.topo{position:sticky;top:0;z-index:20;background:rgba(255,255,255,.92);backdrop-filter:saturate(180%) blur(16px);-webkit-backdrop-filter:saturate(180%) blur(16px);border-bottom:1px solid var(--linha)}
.topo .w{display:flex;align-items:center;gap:32px;height:72px}
.topo .logo img{height:44px;width:auto;margin-left:-12px}
.menu{display:flex;align-items:center;gap:4px;margin-left:auto;font-size:15px;font-weight:500}
.menu>a{padding:8px 12px;border-radius:8px;color:var(--suave);transition:color .2s,background .2s}
.menu>a:hover,.menu>a[aria-current]{color:var(--tinta);background:var(--claro)}
.menu .btn{margin-left:12px}.menu>a.btn{color:#fff;background:var(--noite)}.menu>a.btn:hover{background:#13285a;color:#fff}
.abrir{display:none;margin-left:auto;background:none;border:1px solid var(--linha);border-radius:12px;width:44px;height:44px;place-items:center;color:var(--tinta);cursor:pointer}
/* botões */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;height:48px;padding:0 24px;border-radius:12px;font-weight:600;font-size:15px;white-space:nowrap;border:1px solid transparent;transition:transform .2s,background .2s,border-color .2s,box-shadow .2s}
.btn:hover{transform:translateY(-1px)}
.btn-lua{background:var(--lua);color:var(--noite);box-shadow:0 4px 16px rgba(117,200,242,.3)}.btn-lua:hover{background:#8fd4f6}
.btn-noite{background:var(--noite);color:#fff}.btn-noite:hover{background:#13285a}
.btn-contorno{border-color:#cdd6e1;color:var(--tinta);background:#fff}.btn-contorno:hover{border-color:var(--tinta)}
.btn-claro{border-color:rgba(255,255,255,.25);color:#fff}.btn-claro:hover{border-color:rgba(255,255,255,.6)}
.topo .btn{height:40px;padding:0 16px;font-size:14px}
.acoes{display:flex;flex-wrap:wrap;gap:12px;margin-top:32px}
.link{display:inline-flex;align-items:center;gap:8px;color:var(--azul);font-weight:600;font-size:15px;transition:gap .2s}.link:hover{gap:12px}
/* tipografia */
.kick{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--azul);margin-bottom:16px}
h1{font-size:clamp(40px,5.4vw,64px);line-height:1.04;letter-spacing:-.035em;font-weight:800;color:var(--tinta)}
h2{font-size:clamp(30px,3.6vw,44px);line-height:1.1;letter-spacing:-.03em;font-weight:800;color:var(--tinta)}
h3{font-size:19px;line-height:1.3;letter-spacing:-.015em;font-weight:700;color:var(--tinta)}
.lead{font-size:20px;line-height:1.55;color:var(--suave);max-width:620px;margin-top:24px}
.sub{font-size:18px;color:var(--suave);max-width:640px;margin-top:16px}
.selo{display:inline-flex;align-items:center;gap:8px;padding:6px 14px;border-radius:999px;font-size:13px;font-weight:600;background:rgba(117,200,242,.12);color:var(--lua);border:1px solid rgba(117,200,242,.25);margin-bottom:24px}
.selo:before{content:"";width:6px;height:6px;border-radius:50%;background:var(--lua);box-shadow:0 0 0 4px rgba(117,200,242,.2)}
/* hero */
.heroi{position:relative;background:var(--noite);color:#fff;overflow:hidden;padding:96px 0 112px}
.heroi:before{content:"";position:absolute;width:720px;height:720px;right:-160px;top:-260px;border-radius:50%;background:radial-gradient(circle,rgba(117,200,242,.22),transparent 65%);pointer-events:none}
.heroi:after{content:"";position:absolute;inset:0;pointer-events:none;background-image:radial-gradient(rgba(255,255,255,.5) 1px,transparent 1px);background-size:48px 48px;opacity:.07}
.heroi .w{position:relative;z-index:1}
.heroi-grade{display:grid;grid-template-columns:1fr 1.05fr;gap:64px;align-items:center}
.heroi h1{color:#fff}.heroi h1 em{font-style:normal;color:var(--lua)}.heroi .lead{color:#aebcd3}
.heroi .nota{margin-top:24px;font-size:14px;color:#8494b0;display:flex;gap:24px;flex-wrap:wrap}.heroi .nota span{display:inline-flex;gap:8px;align-items:center}.heroi .nota .ic{color:var(--lua)}
.pagina-topo{background:var(--noite);color:#fff;padding:88px 0 80px;position:relative;overflow:hidden}
.pagina-topo:before{content:"";position:absolute;width:560px;height:560px;right:-120px;top:-240px;border-radius:50%;background:radial-gradient(circle,rgba(117,200,242,.18),transparent 65%)}
.pagina-topo .w{position:relative}.pagina-topo h1{color:#fff;max-width:860px}.pagina-topo .lead{color:#aebcd3}.pagina-topo .kick{color:var(--lua)}
/* mock do produto */
.app{background:#fff;border-radius:16px;overflow:hidden;color:var(--texto);font-size:13px;box-shadow:0 40px 80px rgba(0,0,0,.45),0 0 0 1px rgba(255,255,255,.08)}
.app-barra{display:flex;align-items:center;gap:8px;height:40px;padding:0 16px;background:#f3f6fa;border-bottom:1px solid var(--linha)}
.app-barra span{width:10px;height:10px;border-radius:50%;background:#d9e1ea}.app-barra b{margin-left:12px;font-size:12px;color:var(--suave);font-weight:600}
.app-corpo{display:grid;grid-template-columns:56px 200px 1fr;min-height:400px}
.app-lado{background:var(--noite);display:flex;flex-direction:column;align-items:center;gap:12px;padding:16px 0;color:#7f93b5}
.app-lado .ic{width:20px;height:20px}.app-lado .on{color:var(--lua)}
.app-lista{border-right:1px solid var(--linha);padding:8px;display:grid;align-content:start;gap:4px}
.app-lista .filtro{display:flex;gap:4px;padding:4px 4px 8px;font-size:11px;color:var(--suave)}.app-lista .filtro i{font-style:normal;padding:2px 8px;border-radius:999px;background:var(--claro)}.app-lista .filtro i:first-child{background:var(--noite);color:#fff}
.app-lista li{display:grid;grid-template-columns:32px 1fr;gap:8px;align-items:center;padding:8px;border-radius:10px;position:relative}
.app-lista li.on{background:#eaf6fd}
.av{width:32px;height:32px;border-radius:50%;display:grid;place-items:center;font-weight:700;font-size:12px;color:#fff}
.app-lista strong{display:block;font-size:12px;color:var(--tinta);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.app-lista small{display:block;font-size:11px;color:var(--apagado);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.app-lista em{position:absolute;top:8px;right:8px;font-style:normal;font-size:9px;font-weight:600;padding:1px 6px;border-radius:999px}
.c-wa{background:#e6f7ee;color:#1a7f4b}.c-ig{background:#fde8f1;color:#b3246a}.c-site{background:#eaf1fb;color:#2b5d94}
.app-chat{display:flex;flex-direction:column;background:#fafcfe}
.app-chat header{display:flex;align-items:center;gap:8px;padding:12px 16px;border-bottom:1px solid var(--linha);font-weight:600;font-size:12px;color:var(--tinta)}
.app-chat header span{margin-left:auto;font-size:11px;font-weight:500;color:#1a7f4b;display:inline-flex;align-items:center;gap:4px}
.msgs{padding:16px;display:flex;flex-direction:column;gap:8px;flex:1}
.m{max-width:84%;padding:8px 12px;border-radius:12px;line-height:1.45}
.m.cli{background:#fff;border:1px solid var(--linha);align-self:flex-start}
.m.ia{background:var(--noite);color:#fff;align-self:flex-end}
.m .q{display:flex;align-items:center;gap:4px;font-size:10px;font-weight:700;color:var(--lua);margin-bottom:2px}
.m.nota{align-self:center;background:#fff7e6;color:#8a5a00;font-size:11px;border:1px dashed #f0c674}
.feito{align-self:center;display:inline-flex;align-items:center;gap:8px;font-size:11px;color:#1a7f4b;background:#e6f7ee;padding:4px 12px;border-radius:999px}
.fila{background:#fff;border:1px solid var(--linha);border-radius:20px;padding:24px;box-shadow:var(--sombra);display:grid;gap:16px}
.fila h4{font-size:13px;color:var(--apagado);font-weight:600;text-transform:uppercase;letter-spacing:.08em}
.filas{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.filas div{border:1px solid var(--linha);border-radius:12px;padding:16px}.filas b{display:block;font-size:28px;color:var(--tinta);letter-spacing:-.02em}.filas span{font-size:13px;color:var(--suave)}
.repasse{border:1px solid #b9def3;background:#f2f9fd;border-radius:12px;padding:16px;display:grid;gap:8px;font-size:14px}.repasse .t{display:flex;align-items:center;gap:8px;font-weight:700;color:var(--tinta)}.repasse .t .ic{color:var(--azul)}.repasse p{color:var(--suave)}
.repasse .pes{display:flex;align-items:center;gap:8px;font-size:13px;color:var(--tinta)}.repasse .pes .av{width:24px;height:24px;font-size:11px}
/* faixas e seções */
.faixa-canais{border-bottom:1px solid var(--linha);padding:32px 0}
.faixa-canais .w{display:flex;align-items:center;gap:32px;flex-wrap:wrap;justify-content:space-between}
.faixa-canais p{font-size:14px;color:var(--apagado);font-weight:500}
.canais{display:flex;gap:12px;flex-wrap:wrap}
.canais span{display:inline-flex;align-items:center;gap:8px;padding:8px 16px;border:1px solid var(--linha);border-radius:999px;font-size:14px;font-weight:600;color:var(--tinta)}
.canais .ic{color:var(--azul)}
.s{padding:112px 0}.s-claro{background:var(--claro)}.s-noite{background:var(--noite);color:#fff}.s-noite h2{color:#fff}.s-noite .sub{color:#aebcd3}
.cab{margin-bottom:56px;max-width:760px}
.cab-linha{max-width:none;display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap}
.g{display:grid;gap:24px}.g2{grid-template-columns:repeat(2,1fr)}.g3{grid-template-columns:repeat(3,1fr)}.g4{grid-template-columns:repeat(4,1fr)}
.card{background:#fff;border:1px solid var(--linha);border-radius:var(--raio);padding:32px;transition:border-color .25s,box-shadow .25s,transform .25s}
.card h3{margin:24px 0 8px}.card p{color:var(--suave);font-size:15px}
.card:hover{border-color:#b9def3;box-shadow:var(--sombra)}
.ib{width:48px;height:48px;border-radius:12px;display:grid;place-items:center;background:#e8f5fc;color:var(--azul)}
.passos{display:grid;grid-template-columns:repeat(3,1fr);gap:32px}
.passos li{border-top:2px solid var(--linha);padding-top:24px;position:relative}
.passos li:before{content:"";position:absolute;top:-2px;left:0;width:48px;height:2px;background:var(--lua)}
.passos span{font-size:14px;font-weight:700;color:var(--azul)}.passos h3{margin:8px 0}.passos p{color:var(--suave);font-size:15px}
.duas{display:grid;grid-template-columns:1fr 1fr;gap:64px;align-items:center}
.lista{display:grid;gap:12px;margin-top:24px}.lista li{display:flex;gap:12px;align-items:flex-start;font-size:16px;color:var(--texto)}.lista .ic{color:var(--azul);margin-top:3px}
.pedidos{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}
.pedido{border:1px solid var(--linha);border-radius:var(--raio);overflow:hidden;background:#fff;display:flex;flex-direction:column}
.pedido .p{display:flex;gap:12px;padding:20px 24px;font-weight:600;color:var(--tinta);background:#fff}
.pedido .p .ic{color:var(--apagado);margin-top:2px}
.pedido .r{flex:1;display:flex;gap:12px;padding:16px 24px;background:var(--claro);color:var(--suave);font-size:15px;border-top:1px solid var(--linha)}
.pedido .r .ic{color:var(--azul);margin-top:3px}
.nota-ex{font-size:13px;color:var(--apagado);margin-top:16px}
/* planos */
.planos{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px}
.plano{min-width:0;border:1px solid var(--linha);border-radius:var(--raio);padding:28px 20px;display:flex;flex-direction:column;background:#fff;position:relative}
.plano.d{border:2px solid var(--lua);box-shadow:0 16px 40px rgba(29,111,163,.14)}
.plano .tag{position:absolute;top:-12px;left:24px;background:var(--noite);color:var(--lua);font-size:11px;font-weight:700;padding:4px 10px;border-radius:999px;letter-spacing:.04em}
.plano>svg{width:32px;height:32px}.plano h3{margin-top:16px}
.plano .pr{font-size:30px;white-space:nowrap;font-weight:800;letter-spacing:-.03em;color:var(--tinta);margin:8px 0 4px}.plano .pr small{font-size:14px;font-weight:500;color:var(--apagado)}
.plano>p{font-size:14px;color:var(--suave)}
.plano ul{margin:20px 0 24px;display:grid;gap:10px;flex:1}.plano li{display:flex;gap:8px;font-size:14px;color:var(--texto)}.plano li .ic{color:var(--azul);margin-top:2px}
.plano .btn{height:44px;font-size:14px}
/* faq */
.faq{max-width:840px}.faq details{border-bottom:1px solid var(--linha);padding:24px 0}.faq summary{cursor:pointer;font-weight:700;font-size:18px;color:var(--tinta);list-style:none;display:flex;justify-content:space-between;gap:16px}
.faq summary::-webkit-details-marker{display:none}.faq summary:after{content:"+";font-weight:400;font-size:24px;line-height:1;color:var(--azul)}.faq details[open] summary:after{content:"−"}
.faq p{color:var(--suave);margin-top:12px;font-size:16px}
/* chamada */
.chamada{display:flex;justify-content:space-between;align-items:center;gap:48px;flex-wrap:wrap}.chamada h2{max-width:640px}.chamada .acoes{margin-top:0}
.contato-g{display:grid;grid-template-columns:1.2fr 1fr;gap:48px;align-items:start}
.canal{display:flex;gap:16px;align-items:center;padding:24px;border:1px solid var(--linha);border-radius:var(--raio);color:var(--suave);transition:border-color .2s}.canal b{display:block;color:var(--tinta)}
a.canal:hover{border-color:#b9def3}
/* rodapé */
.rodape{background:var(--noite);color:#9fb0cb;font-size:14px;padding:80px 0 32px}
.rodape-g{display:grid;grid-template-columns:1.6fr repeat(3,1fr);gap:48px}
.rodape h4{color:#fff;font-size:14px;margin-bottom:16px}.rodape-g>div:not(:first-child){display:flex;flex-direction:column;gap:12px}
.rodape a:hover{color:#fff}.rodape .marca-luar{display:inline-flex;align-items:center;gap:12px;color:#fff;font-size:22px;letter-spacing:.32em;font-weight:500}.rodape .marca-luar svg{width:32px;height:32px}.rodape .marca p{margin:16px 0;max-width:320px;font-size:15px}
.rodape .rt{display:inline-flex;align-items:center;gap:8px;color:#c9d6ea}
.rodape-legal{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;margin-top:64px;padding-top:32px;border-top:1px solid rgba(255,255,255,.08);font-size:13px;color:#7083a3}
@media (prefers-reduced-motion:no-preference){.surge{opacity:0;transform:translateY(16px);transition:opacity .35s ease,transform .35s ease}.surge.vis{opacity:1;transform:none}}
@media (max-width:1080px){
.menu{position:fixed;inset:112px 0 0;background:#fff;flex-direction:column;align-items:stretch;padding:24px 32px;gap:4px;transform:translateX(100%);transition:transform .25s;overflow-y:auto}
.menu.aberto{transform:none}.menu>a{padding:16px 0;font-size:17px;border-bottom:1px solid var(--linha);border-radius:0;background:none!important}.menu .btn{margin:24px 0 0}
.abrir{display:grid}
.heroi-grade,.duas,.contato-g{grid-template-columns:1fr}
.g4,.planos{grid-template-columns:repeat(2,1fr)}
.rodape-g{grid-template-columns:repeat(2,1fr)}.rodape-g>div:first-child{grid-column:1/-1}}
@media (max-width:720px){
.w{padding:0 20px}.menu{inset:104px 0 0}
.g2,.g3,.g4,.planos,.passos,.pedidos{grid-template-columns:1fr}
.heroi{padding:64px 0 72px}.s{padding:72px 0}.pagina-topo{padding:64px 0}
.app-corpo{grid-template-columns:1fr}.app-lado,.app-lista{display:none}
.rodape-g{grid-template-columns:1fr}.lead{font-size:18px}.aviso a{display:block;margin:4px 0 0}}
"""

JS = """(()=>{const it=document.querySelectorAll('.surge');if('IntersectionObserver'in window){const o=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('vis');o.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});it.forEach(e=>o.observe(e))}else it.forEach(e=>e.classList.add('vis'));
const b=document.querySelector('.abrir'),m=document.getElementById('menu');if(b&&m){b.addEventListener('click',()=>{const a=m.classList.toggle('aberto');b.setAttribute('aria-expanded',String(a));document.body.style.overflow=a?'hidden':''});m.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{m.classList.remove('aberto');document.body.style.overflow=''}))}})();"""

NAV = [("/produto/", "Produto"), ("/atendimento/", "Atendimento"), ("/espaco-de-trabalho/", "Espaço de trabalho"),
       ("/estudio/", "Estúdio"), ("/solucoes/", "Soluções"), ("/planos/", "Planos"), ("/contato/", "Contato")]


def page(route: str, title: str, desc: str, body: str, arquivo: str | None = None) -> None:
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == route else ""}>{t}</a>' for h, t in NAV)
    doc = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#0a1733">
<link rel="canonical" href="{SITE}{route}">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32x32.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="LUAR"><meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}"><meta property="og:image" content="{SITE}/assets/favicon-512x512.png">
<link rel="stylesheet" href="/assets/luar.css?v={VERSAO_CSS}">
</head>
<body>
{SPRITE}
<div class="aviso"><b>Lançamento em breve.</b> Entre na lista de espera e seja avisado primeiro.<a href="{ESPERA}" target="_blank" rel="noopener">Quero entrar</a></div>
<header class="topo"><div class="w">
<a class="logo" href="/" aria-label="LUAR, início"><img src="/assets/logo.svg" alt="LUAR" width="400" height="150"></a>
<nav class="menu" id="menu" aria-label="Principal">{nav}<a class="btn btn-noite" href="{ESPERA}" target="_blank" rel="noopener">Lista de espera</a></nav>
<button class="abrir" type="button" aria-label="Abrir menu" aria-controls="menu" aria-expanded="false">{ic("menu")}</button>
</div></header>
<main>
{body}
</main>
<footer class="rodape"><div class="w">
<div class="rodape-g">
<div class="marca"><a class="marca-luar" href="/" aria-label="LUAR"><svg viewBox="0 0 100 100" aria-hidden="true"><path fill="#75C8F2" fill-rule="evenodd" d="M50 0A50 50 0 1 1 50 100A50 50 0 1 1 50 0ZM40.6 10.99A39.6 39.6 0 0 1 84.85 67.99A50.89 50.89 0 0 0 40.6 10.99Z"/></svg>LUAR</a>
<p>Atendimento e operação com IA, num espaço de trabalho só da sua empresa.</p>
<a class="rt" href="https://rangeltech.net" target="_blank" rel="noopener">Um produto Rangel Tech {ic("externo", "ic ic-p")}</a></div>
<div><h4>Produto</h4><a href="/produto/">Recursos</a><a href="/atendimento/">Atendimento</a><a href="/espaco-de-trabalho/">Espaço de trabalho</a><a href="/estudio/">Estúdio</a><a href="/planos/">Planos</a></div>
<div><h4>Legal</h4><a href="/politica-de-privacidade/">Privacidade</a><a href="/termos-de-uso/">Termos de uso</a><a href="/uso-aceitavel/">Uso aceitável</a><a href="/exclusao-de-dados/">Exclusão de dados</a><a href="/cookies/">Cookies</a></div>
<div><h4>Contato</h4><a href="{DEMO}" target="_blank" rel="noopener">WhatsApp {WA_TXT}</a><a href="mailto:{EMAIL}">{EMAIL}</a><span>Seg. a sex., 9h às 18h</span></div>
</div>
<div class="rodape-legal"><span>© 2026 Rangel Tecnologia e Informação Ltda · CNPJ 65.505.647/0001-10</span><span>Av. Rio Grande do Sul, 343, sala 03, Setor Campinas, Goiânia/GO · CEP 74.520-070</span></div>
</div></footer>
<script>{JS}</script>
</body>
</html>
"""
    out = PUBLIC / (arquivo or (route.strip("/") + "/index.html" if route != "/" else "index.html"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding="utf-8", newline="\n")
    print("ok", route)


# ---------------------------------------------------------------- blocos
def topo_pagina(kick: str, titulo: str, texto: str) -> str:
    return f'<section class="pagina-topo"><div class="w"><span class="kick">{kick}</span><h1>{titulo}</h1><p class="lead">{texto}</p><div class="acoes"><a class="btn btn-lua" href="{ESPERA}" target="_blank" rel="noopener">Entrar na lista de espera {ic("seta")}</a><a class="btn btn-claro" href="{DEMO}" target="_blank" rel="noopener">Agendar demonstração</a></div></div></section>'


def chamada(titulo="Seja um dos primeiros a usar a LUAR.", texto="Entre na lista de espera. Avisamos no lançamento e você garante a condição de lançamento.") -> str:
    return f'<section class="s s-noite"><div class="w chamada"><div><h2>{titulo}</h2><p class="sub">{texto}</p></div><div class="acoes"><a class="btn btn-lua" href="{ESPERA}" target="_blank" rel="noopener">Entrar na lista de espera {ic("seta")}</a><a class="btn btn-claro" href="{DEMO}" target="_blank" rel="noopener">{ic("chat")}Agendar demonstração</a></div></div></section>'


def app_mock() -> str:
    conv = [("M", "#2c8fc4", "Mariana Costa", "Quero remarcar para sexta", "WhatsApp", "c-wa", "on"),
            ("B", "#b3246a", "@loja.bella", "Vocês entregam em Anápolis?", "Instagram", "c-ig", ""),
            ("R", "#3b7a57", "Ricardo Alves", "Preciso da segunda via", "Site", "c-site", ""),
            ("D", "#c27c0e", "Distribuidora Sol", "Pedido 4471 confirmado", "WhatsApp", "c-wa", ""),
            ("J", "#7a5c99", "Juliana Prado", "Qual o valor da consulta?", "Instagram", "c-ig", "")]
    lis = "".join(f'<li class="{on}"><span class="av" style="background:{cor}">{l}</span><span><strong>{n}</strong><small>{m}</small></span><em class="{cc}">{c}</em></li>'
                  for l, cor, n, m, c, cc, on in conv)
    return f"""<div class="app" role="img" aria-label="Tela de atendimento da LUAR: conversas de WhatsApp, Instagram e site numa caixa só, com o agente de IA respondendo">
<div class="app-barra"><span></span><span></span><span></span><b>LUAR · Atendimento</b></div>
<div class="app-corpo">
<div class="app-lado">{ic("inbox", "ic on")}{ic("colunas")}{ic("bot")}{ic("camadas")}{ic("relogio")}</div>
<ul class="app-lista"><div class="filtro"><i>Todas</i><i>Minhas</i><i>IA</i></div>{lis}</ul>
<div class="app-chat"><header>Mariana Costa <span>{ic("check", "ic ic-p")}Agente ativo</span></header>
<div class="msgs">
<div class="m cli">Oi, quero remarcar meu horário de quarta para sexta, pode ser?</div>
<div class="m ia"><span class="q">{ic("brilho", "ic ic-p")} Agente LUAR</span>Claro, Mariana. Sexta tenho 9h, 14h e 16h30. Qual fica melhor?</div>
<div class="m cli">14h, por favor</div>
<div class="m ia"><span class="q">{ic("brilho", "ic ic-p")} Agente LUAR</span>Pronto: sexta às 14h confirmado. Te mando um lembrete na véspera.</div>
<div class="feito">{ic("check", "ic ic-p")} Agenda atualizada · lembrete programado</div>
</div></div></div></div>"""


def fila_mock() -> str:
    return f"""<div class="fila" role="img" aria-label="Filas de atendimento e um repasse da IA para uma pessoa com resumo">
<h4>Filas de hoje</h4>
<div class="filas"><div><b>38</b><span>Vendas</span></div><div><b>12</b><span>Suporte</span></div><div><b>5</b><span>Financeiro</span></div></div>
<div class="repasse"><div class="t">{ic("bot")}Repasse da IA para a equipe</div>
<p>Cliente pede desconto no combo família. Já escolheu 2 itens, entrega hoje às 20h, bairro Setor Bueno.</p>
<div class="pes"><span class="av" style="background:#3b7a57">A</span>Ana, equipe de vendas, assumiu a conversa</div></div>
<div class="repasse"><div class="t">{ic("check")}Devolvido para a IA</div><p>Desconto de R$ 10 aplicado. A IA segue com a confirmação do pedido.</p></div>
</div>"""


def pedidos_html(itens) -> str:
    cards = "".join(f'<div class="pedido surge"><div class="p">{ic("chat")}<span>{html.escape(u)}</span></div><div class="r">{ic("brilho")}<span>{html.escape(a)}</span></div></div>' for u, a in itens)
    return f'<div class="pedidos">{cards}</div><p class="nota-ex">Exemplos ilustrativos de pedidos.</p>'


def planos_html() -> str:
    cards = ""
    for p in PLANOS:
        li = "".join(f'<li>{ic("check", "ic ic-p")}{html.escape(i)}</li>' for i in p["itens"])
        tag = '<span class="tag">RECOMENDADO</span>' if p.get("destaque") else ""
        btn = "btn-lua" if p.get("destaque") else "btn-contorno"
        cards += (f'<div class="plano{" d" if p.get("destaque") else ""} surge">{tag}<svg viewBox="0 0 32 32" aria-hidden="true">{FASES[p["k"]]}</svg><h3>{p["nome"]}</h3>'
                  f'<div class="pr">R$ {p["preco"]}<small>/mês</small></div><p>{p["p"]}</p><ul>{li}</ul>'
                  f'<a class="btn {btn}" href="{wa("Olá! Quero entrar na lista de espera da LUAR no plano " + p["nome"] + ".")}" target="_blank" rel="noopener">Reservar este plano</a></div>')
    return f'<div class="planos">{cards}</div><p class="nota-ex">Valores de lançamento, a partir de, sujeitos a confirmação. Implantação cobrada à parte. Limites de uso conforme o plano e a <a href="/uso-aceitavel/" style="color:var(--azul)">Política de Uso Aceitável</a>.</p>'


def faq_html() -> str:
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ) + "</div>"


def cards(itens, colunas="g4") -> str:
    return f'<div class="g {colunas}">' + "".join(f'<div class="card surge"><span class="ib">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>' for i, t, d in itens) + "</div>"


CANAIS = f'<div class="canais"><span>{ic("chat")}WhatsApp</span><span>{ic("camadas")}Instagram</span><span>{ic("globo")}Facebook</span><span>{ic("video")}TikTok</span><span>{ic("email")}E-mail</span><span>{ic("monitor")}Chat do site</span></div>'


# ---------------------------------------------------------------- páginas
def home() -> None:
    body = f"""
<section class="heroi"><div class="w heroi-grade">
<div><span class="selo">Lançamento em breve</span>
<h1>Peça no chat.<br><em>A LUAR faz.</em></h1>
<p class="lead">Atenda seus clientes no WhatsApp, Instagram e site numa caixa só, e peça ao seu agente de IA para criar sites, sistemas e relatórios, num espaço de trabalho exclusivo da sua empresa.</p>
<div class="acoes"><a class="btn btn-lua" href="{ESPERA}" target="_blank" rel="noopener">Entrar na lista de espera {ic("seta")}</a><a class="btn btn-claro" href="{DEMO}" target="_blank" rel="noopener">Agendar demonstração</a></div>
<div class="nota"><span>{ic("check", "ic ic-p")}Sem comprar servidor</span><span>{ic("check", "ic ic-p")}Sem time de TI</span><span>{ic("check", "ic ic-p")}Suporte com pessoas</span></div></div>
<div>{app_mock()}</div>
</div></section>
<section class="faixa-canais"><div class="w"><p>Todos os seus canais numa caixa de entrada</p>{CANAIS}</div></section>

<section class="s"><div class="w">
<div class="cab"><span class="kick">Plataforma</span><h2>Atendimento, agentes e operação no mesmo lugar.</h2><p class="sub">Canais soltos, tarefas manuais e contexto perdido viram uma operação só, com IA trabalhando junto da sua equipe.</p></div>
{cards(RECURSOS)}
</div></section>

<section class="s s-claro"><div class="w duas">
<div><span class="kick">Atendimento</span><h2>IA que atende. Pessoas que assumem.</h2>
<p class="sub">A IA resolve o que dá e passa o resto para uma pessoa, com resumo escrito. Filas por assunto e Kanban de negócios ao lado das conversas.</p>
<ul class="lista"><li>{ic("check")}Repasse entre IA e pessoa com um clique</li><li>{ic("check")}Notas internas que o cliente não vê</li><li>{ic("check")}Filas por assunto: vendas, suporte, financeiro</li><li>{ic("check")}Histórico completo de cada cliente</li></ul>
<div class="acoes"><a class="btn btn-noite" href="/atendimento/">Conhecer o atendimento {ic("seta")}</a></div></div>
<div class="surge">{fila_mock()}</div>
</div></section>

<section class="s"><div class="w">
<div class="cab cab-linha"><div><span class="kick">Espaço de trabalho</span><h2>Do pedido ao resultado.</h2></div><a class="link" href="/espaco-de-trabalho/">Ver o espaço de trabalho {ic("seta", "ic ic-p")}</a></div>
{pedidos_html(PEDIDOS[:4])}
</div></section>

<section class="s s-claro"><div class="w">
<div class="cab"><span class="kick">Como funciona</span><h2>No ar em três passos.</h2></div>
<ol class="passos"><li class="surge"><span>01</span><h3>Conecte seus canais</h3><p>WhatsApp, Instagram, Facebook, TikTok e site numa caixa de entrada só. A nossa equipe faz a conexão com você.</p></li>
<li class="surge"><span>02</span><h3>Ensine seus agentes</h3><p>Suba o cardápio, a tabela de preços e as regras. O agente aprende sem você programar.</p></li>
<li class="surge"><span>03</span><h3>Peça e acompanhe</h3><p>Converse com o Sr Moon, o assistente do dono, e acompanhe tudo no histórico.</p></li></ol>
</div></section>

<section class="s"><div class="w">
<div class="cab cab-linha"><div><span class="kick">Soluções</span><h2>Para o seu tipo de negócio.</h2></div><a class="link" href="/solucoes/">Ver todas {ic("seta", "ic ic-p")}</a></div>
{cards(SEGMENTOS, "g3")}
</div></section>

<section class="s s-claro"><div class="w">
<div class="cab"><span class="kick">Planos</span><h2>Cinco fases. Escolha a sua.</h2><p class="sub">Cada fase acrescenta uma capacidade, do primeiro canal ao estúdio completo.</p></div>
{planos_html()}
</div></section>

<section class="s"><div class="w">
<div class="cab"><span class="kick">Dúvidas</span><h2>Perguntas frequentes.</h2></div>{faq_html()}
</div></section>
{chamada()}"""
    page("/", "LUAR · Atendimento e operação com IA", "Atenda clientes em vários canais e peça ao seu agente de IA para criar sites, sistemas e relatórios, num espaço de trabalho só da sua empresa.", body)


def produto() -> None:
    page("/produto/", "Produto · LUAR", "Canais, agentes, filas, Kanban, tarefas agendadas e espaço de trabalho num só lugar.",
         topo_pagina("Produto", "Tudo o que o seu atendimento precisa, num lugar só.", "Canais, agentes de IA, filas, Kanban, tarefas agendadas e um espaço de trabalho exclusivo da sua empresa.")
         + f'<section class="s"><div class="w">{cards(RECURSOS)}</div></section>'
         + f'<section class="s s-claro"><div class="w"><div class="cab"><span class="kick">Canais</span><h2>Onde o seu cliente estiver.</h2></div>{CANAIS}</div></section>'
         + chamada())


def atendimento() -> None:
    page("/atendimento/", "Atendimento · LUAR", "IA e pessoas na mesma fila, filas por assunto, Kanban e vários canais.",
         topo_pagina("Atendimento", "IA que atende. Pessoas que assumem.", "A IA resolve o que dá e passa o resto para uma pessoa, com resumo escrito. A pessoa lê o histórico e as notas internas, e devolve para a IA com um clique.")
         + f'<section class="s"><div class="w duas"><div>{fila_mock()}</div><div><span class="kick">Repasse</span><h2>Ninguém começa do zero.</h2><ul class="lista">'
         + f'<li>{ic("check")}Cliente: "Vocês entregam hoje à noite?" A IA responde, mostra o cardápio e anota o pedido.</li>'
         + f'<li>{ic("check")}Cliente pede desconto: a IA passa para uma pessoa com o resumo da conversa.</li>'
         + f'<li>{ic("check")}A pessoa fecha a venda, registra uma nota interna e devolve para a IA.</li></ul><p class="nota-ex">Exemplo ilustrativo.</p></div></div></section>'
         + f'<section class="s s-claro"><div class="w">{cards([("colunas", "Filas", "Vendas, suporte, financeiro: cada assunto na sua fila, com responsáveis."), ("camadas", "Kanban", "Seus negócios em quadro, ao lado das conversas."), ("inbox", "Canais", "WhatsApp, Instagram, Facebook, TikTok, e-mail e site.")], "g3")}</div></section>'
         + chamada())


def espaco() -> None:
    page("/espaco-de-trabalho/", "Espaço de trabalho · LUAR", "Um ambiente só da sua empresa, onde o agente cria sites e sistemas e trabalha nos seus computadores.",
         topo_pagina("Espaço de trabalho", "Peça. O agente trabalha.", "Cada empresa tem o seu espaço, privado. O agente cria sites e sistemas e eles sobem ali, sem você comprar hospedagem nem servidor.")
         + f'<section class="s"><div class="w">{pedidos_html(PEDIDOS)}</div></section>'
         + f'<section class="s s-claro"><div class="w duas"><div><span class="kick">Seus computadores</span><h2>Até um computador antigo vira servidor.</h2><p class="sub">Instale um pequeno programa, dê um nome ao computador e ele aparece na plataforma. Funciona em Windows e Linux, em todos os planos.</p>'
         + f'<ul class="lista"><li>{ic("check")}O arquivo não sai do seu computador; só texto trafega</li><li>{ic("check")}Online e offline aparecem no painel</li><li>{ic("check")}Você decide o que o agente pode fazer</li></ul></div>'
         + f'<div class="g g2">{"".join(f"<div class=card><span class=ib>{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>" for i, t, d in [("monitor", "Windows e Linux", "Instalação em minutos."), ("escudo", "Seguro", "Conexão criptografada e permissões por pessoa."), ("pasta", "Seus arquivos", "Editados onde estão."), ("relogio", "Agendado", "Tarefas no horário que você quiser.")])}</div></div></section>'
         + chamada())


def estudio() -> None:
    page("/estudio/", "Estúdio · LUAR", "Edite e gere vídeos, imagens e voz sob demanda, com avatar da sua própria imagem.",
         topo_pagina("Estúdio", "Vídeo, imagem e voz, pelo chat.", "Peça para editar um vídeo, tirar o silêncio, colocar legenda, gerar um vídeo de apresentação ou criar um avatar com a sua própria imagem. No plano Eclipse.")
         + f'<section class="s"><div class="w">{cards([("video", "Edição de vídeo", "Cortes, silêncio removido e legenda, pedidos em português."), ("brilho", "Geração de imagem", "Peças para redes sociais e site, no estilo da sua marca."), ("chat", "Voz", "Narração para vídeos e mensagens."), ("escudo", "Com consentimento", "O Estúdio usa a sua imagem e a de quem autorizou, conforme a Política de Uso Aceitável.")])}</div></section>'
         + chamada())


def solucoes() -> None:
    page("/solucoes/", "Soluções · LUAR", "Para cada tipo de negócio, um atendimento que trabalha de verdade.",
         topo_pagina("Soluções", "Para o seu tipo de negócio.", "A LUAR se adapta ao seu processo: o agente aprende com os seus materiais e a sua equipe assume quando precisa.")
         + f'<section class="s"><div class="w">{cards(SEGMENTOS, "g3")}</div></section>' + chamada())


def planos() -> None:
    page("/planos/", "Planos · LUAR", "Nova, Crescente, Quarto, Cheia e Eclipse: do primeiro canal ao estúdio completo.",
         topo_pagina("Planos", "Cinco fases da lua.", "Cada fase acrescenta uma capacidade. Reserve o seu plano na lista de espera e garanta o valor de lançamento.")
         + f'<section class="s"><div class="w">{planos_html()}</div></section>'
         + f'<section class="s s-claro"><div class="w"><div class="cab"><span class="kick">Dúvidas</span><h2>Perguntas frequentes.</h2></div>{faq_html()}</div></section>' + chamada())


def contato() -> None:
    page("/contato/", "Contato · LUAR", "Fale com a LUAR pelo WhatsApp ou por e-mail.",
         topo_pagina("Contato", "Vamos conversar.", "Uma conversa de 20 minutos para entender seus canais e o que você quer automatizar.")
         + f'<section class="s"><div class="w contato-g"><div><h2>Fale com a equipe da LUAR.</h2><p class="sub">{SUPORTE}.</p></div><div class="g">'
         + f'<a class="canal" href="{DEMO}" target="_blank" rel="noopener"><span class="ib">{ic("chat")}</span><span><b>WhatsApp comercial</b>{WA_TXT}</span></a>'
         + f'<a class="canal" href="mailto:{EMAIL}"><span class="ib">{ic("email")}</span><span><b>E-mail</b>{EMAIL}</span></a>'
         + f'<a class="canal" href="https://rangeltech.net" target="_blank" rel="noopener"><span class="ib">{ic("externo")}</span><span><b>Rangel Tech</b>A empresa por trás da LUAR</span></a></div></div></section>')


def notfound() -> None:
    page("/404", "Página não encontrada · LUAR", "Página não encontrada.",
         f'<section class="pagina-topo"><div class="w"><span class="kick">Erro 404</span><h1>Página não encontrada.</h1><p class="lead">O endereço pode ter mudado.</p><div class="acoes"><a class="btn btn-lua" href="/">Voltar ao início</a></div></div></section>',
         arquivo="404.html")


if __name__ == "__main__":
    (PUBLIC / "assets").mkdir(parents=True, exist_ok=True)
    (PUBLIC / "assets" / "luar.css").write_text(CSS.strip() + "\n", encoding="utf-8", newline="\n")
    for fn in (home, produto, atendimento, espaco, estudio, solucoes, planos, contato, notfound):
        fn()
    urls = ["/", "/produto/", "/atendimento/", "/espaco-de-trabalho/", "/estudio/", "/solucoes/", "/planos/", "/contato/",
            "/politica-de-privacidade/", "/termos-de-uso/", "/uso-aceitavel/", "/exclusao-de-dados/", "/cookies/"]
    (PUBLIC / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                        + "".join(f"<url><loc>{SITE}{u}</loc></url>" for u in urls) + "</urlset>", encoding="utf-8")
    (PUBLIC / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
