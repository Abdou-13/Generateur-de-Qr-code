# 🔲 QR Code Generator

Générateur de QR code simple en Python — mode interactif ou ligne de commande.

## Installation

```bash
pip install qrcode[pil] pillow
```

## Utilisation

### Mode interactif (le plus simple)
```bash
python qr_generator.py
```
Le programme pose les questions une par une.

### Ligne de commande
```bash
# URL simple
python qr_generator.py -t "https://github.com"

# Avec un nom de fichier
python qr_generator.py -t "Bonjour" -o hello.png

# Personnalisé (couleur + style)
python qr_generator.py -t "https://example.com" -s circle --color "#e63946" --bg "#fff0f0"
```

## Options

| Option | Description | Défaut |
|--------|-------------|--------|
| `-t` | Texte ou URL à encoder | *(obligatoire)* |
| `-o` | Nom du fichier de sortie | `qrcode.png` |
| `-s` | Style : `square` `rounded` `circle` `gapped` | `rounded` |
| `--color` | Couleur du QR code (hex) | `#000000` |
| `--bg` | Couleur du fond (hex) | `#ffffff` |
| `-e` | Correction d'erreur : `L` `M` `Q` `H` | `M` |

## Styles disponibles

| Style | Description |
|-------|-------------|
| `square` | Carrés classiques |
| `rounded` | Carrés arrondis |
| `circle` | Modules ronds |
| `gapped` | Carrés espacés |

## Niveaux de correction d'erreur

| Niveau | Tolérance | Usage |
|--------|-----------|-------|
| `L` | 7% | Petit QR code propre |
| `M` | 15% | Usage général *(défaut)* |
| `Q` | 25% | Impression |
| `H` | 30% | Logo superposé, surface abîmée |
