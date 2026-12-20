"""Gera os cards de projeto do README em SVG (assets/cards/*.svg). Uso: python3 assets/gerar-cards.py"""
from html import escape
from pathlib import Path

ACCENT, BG, LINE, CHIP, FG, MUTED = "#5eff9c", "#17181b", "#31343a", "#25272c", "#e8eaed", "#9aa0a8"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
SANS = "system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
W, H = 400, 190

CARDS = [
    ("lumen", "Lumen", "no ar", "estudo de caso →",
     ["Portal onde gestores decidem quem vê cada", "relatório e acompanham as atualizações."],
     ["Next.js 16", "NestJS 11", "PostgreSQL", "TypeScript"]),
    ("stackmap", "Stackmap", "no ar", "estudo de caso →",
     ["Perfil técnico público: cada tecnologia vira um", "chip com nível e anos de experiência."],
     ["Next.js 16", "NestJS", "Drizzle ORM", "PostgreSQL"]),
    ("portfolio", "Este portfólio", "no ar", "ver código →",
     ["Hero de circuito animado, estudos de caso em", "MDX e conteúdo validado no build."],
     ["Next.js 16", "Tailwind v4", "MDX", "TypeScript"]),
    ("synapse", "Synapse", "em construção", "estudo de caso →",
     ["Plataforma multi-tenant de projetos, começando", "pelo serviço de identidade. Código privado."],
     ["NestJS", "Drizzle", "Redis", "BullMQ"]),
]

def svg(titulo, status, destino, linhas, chips):
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(titulo)}: {escape(" ".join(linhas))}">',
           f'<title>{escape(titulo)}</title>',
           f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="{BG}" stroke="{LINE}"/>',
           f'<rect x="20" y="0" width="48" height="3" fill="{ACCENT}"/>',
           f'<text x="20" y="34" font-family="{MONO}" font-size="12" fill="{ACCENT}">// {escape(status)}</text>',
           f'<text x="{W-20}" y="34" text-anchor="end" font-family="{MONO}" font-size="12" fill="{MUTED}">{escape(destino)}</text>',
           f'<text x="20" y="68" font-family="{MONO}" font-size="22" font-weight="700" fill="{FG}">{escape(titulo)}</text>']
    for i, l in enumerate(linhas):
        out.append(f'<text x="20" y="{96 + i*20}" font-family="{SANS}" font-size="13" fill="{MUTED}">{escape(l)}</text>')
    x = 20
    for c in chips:
        w = round(len(c) * 6.6 + 16)
        out.append(f'<rect x="{x}" y="144" width="{w}" height="24" rx="5" fill="{CHIP}"/>')
        out.append(f'<text x="{x + w/2:.1f}" y="160" text-anchor="middle" font-family="{MONO}" font-size="11" fill="#c9ced4">{escape(c)}</text>')
        x += w + 6
    assert x - 6 <= W - 20, f"chips de {titulo} não cabem"
    out.append("</svg>")
    return "\n".join(out) + "\n"

pasta = Path(__file__).parent / "cards"
pasta.mkdir(exist_ok=True)
for slug, titulo, status, destino, linhas, chips in CARDS:
    (pasta / f"{slug}.svg").write_text(svg(titulo, status, destino, linhas, chips), encoding="utf-8")
print("ok:", ", ".join(c[0] for c in CARDS))
