#!/usr/bin/env python3
"""
Générateur de QR Code — simple et personnalisable
"""

import qrcode
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers import (
    RoundedModuleDrawer,
    CircleModuleDrawer,
    SquareModuleDrawer,
    GappedSquareModuleDrawer,
)
import argparse
import sys
import os


# Styles de modules disponibles
STYLES = {
    "square":  SquareModuleDrawer(),
    "rounded": RoundedModuleDrawer(),
    "circle":  CircleModuleDrawer(),
    "gapped":  GappedSquareModuleDrawer(),
}

# Niveaux de correction d'erreur
ERROR_LEVELS = {
    "L": qrcode.constants.ERROR_CORRECT_L,  # 7%
    "M": qrcode.constants.ERROR_CORRECT_M,  # 15%
    "Q": qrcode.constants.ERROR_CORRECT_Q,  # 25%
    "H": qrcode.constants.ERROR_CORRECT_H,  # 30%
}


def make_qr(text, file="qrcode.png", style="rounded", color="#000000", bg="#ffffff", error="M"):
    """Crée un QR code et le sauvegarde."""

    qr = qrcode.QRCode(
        error_correction=ERROR_LEVELS.get(error.upper(), ERROR_LEVELS["M"]),
        box_size=10,
        border=4,
    )
    qr.add_data(text)
    qr.make(fit=True)

    img = qr.make_image(
        image_factory=StyledPilImage,
        module_drawer=STYLES.get(style, STYLES["rounded"]),
        fill_color=color,
        back_color=bg,
    )

    img.save(file)
    return file


def ask(prompt, default=""):
    """Affiche un prompt avec valeur par défaut."""
    val = input(f"{prompt} [{default}] : ").strip()
    return val if val else default


def interactive():
    """Mode interactif : pose les questions une par une."""
    print("\n" + "─" * 45)
    print("   🔲  GÉNÉRATEUR DE QR CODE")
    print("─" * 45)

    text = input("\n📝 Texte ou URL à encoder : ").strip()
    if not text:
        print("❌ Rien à encoder.")
        sys.exit(1)

    file = ask("💾 Nom du fichier de sortie", "qrcode.png")
    if not file.endswith((".png", ".jpg")):
        file += ".png"

    print("\n🎨 Styles : square | rounded | circle | gapped")
    style = ask("Style", "rounded")

    color = ask("🖊️  Couleur (hex)", "#000000")
    bg    = ask("🖼️  Fond    (hex)", "#ffffff")

    print("\n🛡️  Correction : L=7%  M=15%  Q=25%  H=30%")
    error = ask("Niveau", "M").upper()

    print("\n⏳ Génération...")
    out = make_qr(text, file, style, color, bg, error)

    kb = os.path.getsize(out) / 1024
    print(f"\n✅ Fichier créé : {out}  ({kb:.1f} Ko)")
    print("─" * 45 + "\n")


def main():
    parser = argparse.ArgumentParser(
        description="Générateur de QR Code",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
exemples :
  python qr_generator.py                                     ← mode interactif
  python qr_generator.py -t "https://github.com"            ← URL simple
  python qr_generator.py -t "Bonjour" -o hello.png -s circle --color "#e63946"
        """,
    )

    parser.add_argument("-t", "--text",  help="Texte ou URL à encoder")
    parser.add_argument("-o", "--out",   default="qrcode.png",  help="Fichier de sortie  (défaut: qrcode.png)")
    parser.add_argument("-s", "--style", default="rounded",     choices=STYLES.keys(),   help="Style des modules (défaut: rounded)")
    parser.add_argument("--color",       default="#000000",     help="Couleur du QR code (défaut: #000000)")
    parser.add_argument("--bg",          default="#ffffff",     help="Couleur du fond    (défaut: #ffffff)")
    parser.add_argument("-e", "--error", default="M",           choices=ERROR_LEVELS,    help="Correction d'erreur L/M/Q/H (défaut: M)")

    args = parser.parse_args()

    if not args.text:
        interactive()
        return

    print("⏳ Génération...")
    out = make_qr(args.text, args.out, args.style, args.color, args.bg, args.error)
    kb  = os.path.getsize(out) / 1024
    print(f"✅ {out}  ({kb:.1f} Ko)")


if __name__ == "__main__":
    main()
