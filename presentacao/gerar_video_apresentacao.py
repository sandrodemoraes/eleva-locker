#!/usr/bin/env python3
"""Gera PNGs dos slides e MP4 de apresentação ELEVA LOCKER (sem áudio)."""

from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    raise SystemExit("pip install pillow")

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "slides_png"
OUT.mkdir(exist_ok=True)

W, H = 1920, 1080
BG = (10, 46, 36)
ACCENT = (18, 163, 102)
LIGHT = (61, 214, 140)
TEXT = (247, 250, 249)
MUTED = (139, 168, 158)

SLIDES = [
    ("ELEVA LOCKER", "Encomendas inteligentes", "Receba, notifique e retire com segurança — 24h."),
    ("O desafio", "Portaria sobrecarregada", "Pacotes, horários e falta de rastreio."),
    ("A solução", "Deposita → Notifica → Retira", "Simples para operação e morador."),
    ("Morador", "Retirada 24h · WhatsApp · QR", "Código no celular, totem no condomínio."),
    ("Síndico", "Menos conflito", "Logs, relatórios e organização."),
    ("Operação", "Painel web", "Dashboard, encomendas, multi-armário."),
    ("IoT", "ESP32 + compartimentos", "8 a 64 portas — padrão bancada ELEVA."),
    ("Totem", "Modo quiosque", "Experiência profissional no hall."),
    ("Offline-first", "Rede local", "Operação não depende só da internet."),
    ("Escala", "Multi-empresa · Multi-site · API", "Plataforma para crescer."),
    ("Planos", "Starter R$ 199 · Pro R$ 499 · Enterprise", "SaaS + add-ons WhatsApp."),
    ("LGPD", "Segurança e privacidade", "Auditoria e proteção de dados."),
    ("Contato", "Agende uma demonstração", "ELEVA LOCKER — veja na bancada ou piloto."),
]


def font(size, bold=False):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def draw_slide(i, title, headline, body):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([(0, 0), (W, 8)], fill=ACCENT)
    d.text((96, 80), "ELEVA LOCKER", font=font(28, True), fill=LIGHT)
    d.text((96, 200), title, font=font(72, True), fill=TEXT)
    d.text((96, 320), headline, font=font(48, True), fill=LIGHT)
    d.text((96, 420), body, font=font(36), fill=MUTED)
    d.ellipse([(W - 200, H - 200), (W - 80, H - 80)], outline=ACCENT, width=4)
    d.text((W - 165, H - 155), "EL", font=font(40, True), fill=ACCENT)
    path = OUT / f"slide_{i:02d}.png"
    img.save(path)
    return path


def main():
    paths = []
    for i, (t, h, b) in enumerate(SLIDES, 1):
        paths.append(draw_slide(i, t, h, b))
    list_file = ROOT / "slides_concat.txt"
    lines = []
    for p in paths:
        lines.append(f"file '{p}'")
        lines.append("duration 12")
    lines.append(f"file '{paths[-1]}'")
    list_file.write_text("\n".join(lines), encoding="utf-8")

    mp4_repo = ROOT / "eleva_locker_apresentacao_clientes.mp4"
    mp4_art = Path("/opt/cursor/artifacts/eleva_locker_apresentacao_clientes.mp4")

    import subprocess
    cmd = [
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file),
        "-vf", "scale=1920:1080,format=yuv420p",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", str(mp4_repo),
    ]
    subprocess.run(cmd, check=True)
    mp4_art.parent.mkdir(parents=True, exist_ok=True)
    import shutil
    shutil.copy(mp4_repo, mp4_art)
    print(f"OK: {mp4_repo}")
    print(f"OK: {mp4_art}")


if __name__ == "__main__":
    main()