"""Regenera index.toml e o hash em pack.toml, no mesmo formato do `packwiz refresh`.

Rode depois de adicionar, trocar ou remover qualquer arquivo do pack:
    python tools/refresh.py

Quando o packwiz estiver instalado, `packwiz refresh` faz o mesmo e substitui este script.
"""
import hashlib
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Arquivos que nunca entram no index (ferramentas do repositório, não do jogo).
IGNORE = re.compile(
    r"^(\.git/|\.gitignore$|\.gitattributes$|\.packwizignore$|tools/|index\.toml$|pack\.toml$"
    r"|README\.md$|MELHORIAS\.md$|.*\.bat$|.*\.ps1$)"
)

# Configs que o jogador costuma ajustar: o instalador cria se faltarem, mas não sobrescreve depois.
PRESERVE = re.compile(
    r"^config/(.*-client\.(toml|json5?)|embeddium-options\.json|jei/|jade/|mcui/|dynamic_fps\.json"
    r"|entityculling\.json|immediatelyfast\.json|journeymap/)"
)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def toml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main():
    files = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        for name in filenames:
            rel = os.path.relpath(os.path.join(dirpath, name), ROOT).replace("\\", "/")
            if not IGNORE.match(rel):
                files.append(rel)
    files.sort()

    out = ['hash-format = "sha256"', ""]
    for rel in files:
        out.append("[[files]]")
        out.append(f"file = {toml_str(rel)}")
        out.append(f'hash = "{sha256(os.path.join(ROOT, rel))}"')
        if rel.endswith(".pw.toml"):
            out.append("metafile = true")
        if PRESERVE.match(rel):
            out.append("preserve = true")
        out.append("")
    index_path = os.path.join(ROOT, "index.toml")
    with open(index_path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out))

    pack_path = os.path.join(ROOT, "pack.toml")
    with open(pack_path, encoding="utf-8") as f:
        pack = f.read()
    pack = re.sub(r'(\[index\][^\[]*?hash = )"[0-9a-f]*"', rf'\1"{sha256(index_path)}"', pack, flags=re.S)
    with open(pack_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(pack)
    print(f"index.toml: {len(files)} arquivos")


if __name__ == "__main__":
    main()
