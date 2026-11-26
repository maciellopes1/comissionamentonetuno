# Gera index.html (versão instalável) a partir de app.html. Uso: python3 build.py
from pathlib import Path
d = Path(__file__).parent
corpo = (d / "app.html").read_text(encoding="utf-8")
head = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
        '<meta name="theme-color" content="#1f3a52"><link rel="manifest" href="manifest.webmanifest">'
        '<link rel="icon" href="icon.svg"><link rel="apple-touch-icon" href="icon.svg"></head><body>')
(d / "index.html").write_text(head + corpo + "</body></html>", encoding="utf-8")
print("index.html gerado")
