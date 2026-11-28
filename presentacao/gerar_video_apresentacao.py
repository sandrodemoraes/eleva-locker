#!/usr/bin/env python3
"""Gera MP4 de apresentação ELEVA LOCKER com cenas fictícias (entregador + morador)."""

from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
except ImportError:
    raise SystemExit("pip install pillow")

ROOT = Path(__file__).resolve().parent
CENAS = ROOT / "cenas"
OUT = ROOT / "slides_png"
OUT.mkdir(exist_ok=True)

W, H = 1920, 1080
BG = (10, 46, 36)
ACCENT = (18, 163, 102)
LIGHT = (61, 214, 140)
TEXT = (247, 250, 249)
MUTED = (139, 168, 158)

# (tipo, duração, dados...)
SEQUENCIA = [
    ("text", 10, ("ELEVA LOCKER", "Encomendas inteligentes", "Do depósito à retirada — em minutos.")),
    ("cena", 16, (CENAS / "cena_entregador_deposito.jpg", "1 · Depósito", "O entregador coloca o pacote no compartimento.", "Porta abre automaticamente.")),
    ("text", 8, ("Sistema ELEVA", "Código gerado na hora", "Operador ou entregador confirma — pronto.")),
    ("cena", 16, (CENAS / "cena_whatsapp_notificacao.jpg", "2 · Notificação", "O morador recebe o WhatsApp.", "Código de 6 dígitos + endereço do armário.")),
    ("cena", 16, (CENAS / "cena_morador_retirada.jpg", "3 · Retirada", "Digita o código no totem — 24 horas.", "Porta abre. Pacote retirado com segurança.")),
    ("text", 10, ("Para o condomínio", "Menos portaria, mais controle", "Logs, relatórios e operação offline-first.")),
    ("text", 10, ("Plataforma ELEVA", "Painel · Totem · IoT · Multi-site", "Starter a partir de R$ 199/mês.")),
    ("text", 12, ("Agende uma demonstração", "ELEVA LOCKER", "Veja na bancada ou no seu piloto.")),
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


def draw_text_slide(i, title, headline, body):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([(0, 0), (W, 8)], fill=ACCENT)
    d.text((96, 100), "ELEVA LOCKER", font=font(28, True), fill=LIGHT)
    d.text((96, 220), title, font=font(64, True), fill=TEXT)
    d.text((96, 340), headline, font=font(44, True), fill=LIGHT)
    d.text((96, 430), body, font=font(34), fill=MUTED)
    path = OUT / f"frame_{i:02d}.png"
    img.save(path)
    return path


def draw_cena_slide(i, image_path, step, line1, line2):
    if not image_path.exists():
        return draw_text_slide(i, step, line1, line2)

    photo = Image.open(image_path).convert("RGB")
    photo = photo.resize((W, H), Image.Resampling.LANCZOS)
    photo = photo.filter(ImageFilter.GaussianBlur(radius=0.3))

    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.rectangle([(0, H - 280), (W, H)], fill=(10, 46, 36, 210))
    od.rectangle([(0, 0), (W, 6)], fill=(18, 163, 102, 255))

    img = photo.convert("RGBA")
    img = Image.alpha_composite(img, overlay)
    d = ImageDraw.Draw(img)

    d.text((72, H - 250), step, font=font(36, True), fill=LIGHT)
    d.text((72, H - 190), line1, font=font(48, True), fill=TEXT)
    d.text((72, H - 120), line2, font=font(34), fill=MUTED)
    d.text((72, 48), "ELEVA LOCKER", font=font(26, True), fill=LIGHT)

    badge = "Cena ilustrativa · personagens fictícios"
    d.text((72, 90), badge, font=font(22), fill=MUTED)

    path = OUT / f"frame_{i:02d}.png"
    img.convert("RGB").save(path)
    return path


def main():
    paths = []
    durations = []
    for idx, item in enumerate(SEQUENCIA, 1):
        kind = item[0]
        dur = item[1]
        data = item[2:]
        if kind == "text":
            p = draw_text_slide(idx, *data[0])
        else:
            p = draw_cena_slide(idx, *data[0])
        paths.append(p)
        durations.append(dur)

    list_file = ROOT / "slides_concat.txt"
    lines = []
    for p, dur in zip(paths, durations):
        lines.append(f"file '{p}'")
        lines.append(f"duration {dur}")
    lines.append(f"file '{paths[-1]}'")
    list_file.write_text("\n".join(lines), encoding="utf-8")

    mp4_repo = ROOT / "eleva_locker_apresentacao_clientes.mp4"
    mp4_v2 = ROOT / "eleva_locker_apresentacao_clientes_v2.mp4"
    mp4_art = Path("/opt/cursor/artifacts/eleva_locker_apresentacao_clientes.mp4")
    mp4_art_v2 = Path("/opt/cursor/artifacts/eleva_locker_apresentacao_clientes_v2.mp4")

    import subprocess
    cmd = [
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file),
        "-vf", "scale=1920:1080,format=yuv420p",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "25",
        str(mp4_v2),
    ]
    subprocess.run(cmd, check=True)
    import shutil
    shutil.copy(mp4_v2, mp4_repo)
    mp4_art.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(mp4_v2, mp4_art)
    shutil.copy(mp4_v2, mp4_art_v2)

    wa = ROOT / "ELEVA_LOCKER_apresentacao_whatsapp.mp4"
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(mp4_v2),
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an",
            str(wa),
        ],
        check=True,
        capture_output=True,
    )
    shutil.copy(wa, Path("/opt/cursor/artifacts/ELEVA_LOCKER_apresentacao_whatsapp.mp4"))

    print(f"OK: {mp4_v2} (~{sum(durations)}s)")
    print(f"OK: {wa} (WhatsApp)")
    print(f"OK: {mp4_art}")


if __name__ == "__main__":
    main()