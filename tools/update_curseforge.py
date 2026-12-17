"""Atualiza os mods do CurseForge (mods/*.pw.toml com [update.curseforge]) para o arquivo mais novo de 1.20.1 Forge.

    python tools/update_curseforge.py            # mostra o que mudaria
    python tools/update_curseforge.py --apply    # reescreve os metafiles e roda o refresh

Snapshots (beta) contam como versão nova, porque o MineColonies só publica snapshots.
A lista de arquivos vem da api.cfwidget.com, que não pede chave. O jar é baixado do CDN
do CurseForge só para calcular o sha1 e depois é descartado.
"""
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MC = "1.20.1"
LOADER = "Forge"
UA = {"User-Agent": "grimal-pack-updater"}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=600) as r:
        return r.read()


def sha1_of_download(file_id, name, full=True):
    """sha1 do jar no CDN. Com full=False só confere se o arquivo já pode ser baixado."""
    url = f"https://mediafilez.forgecdn.net/files/{file_id // 1000}/{file_id % 1000}/{name}"
    h = hashlib.sha1()
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=600) as r:
        if not full:
            return None
        for chunk in iter(lambda: r.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    apply = "--apply" in sys.argv
    changed = 0
    for path in sorted(glob.glob(os.path.join(ROOT, "mods", "*.pw.toml"))):
        text = open(path, encoding="utf-8").read()
        pid = re.search(r"project-id = (\d+)", text)
        if not pid or "[update.curseforge]" not in text:
            continue
        cur_fid = int(re.search(r"file-id = (\d+)", text).group(1))
        name = re.search(r'^name = "(.*)"', text, re.M).group(1)
        cur_file = re.search(r'^filename = "(.*)"', text, re.M).group(1)
        files = json.loads(get(f"https://api.cfwidget.com/{pid.group(1)}"))["files"]
        files = [f for f in files if MC in f["versions"] and LOADER in f["versions"]]
        files.sort(key=lambda f: f["uploaded_at"], reverse=True)
        for f in files:
            # O mesmo jar às vezes é enviado duas vezes; nesse caso fica o que já funciona.
            if f["id"] == cur_fid or f["name"] == cur_file:
                print(f"{name}: já está no mais novo ({f['name']})")
                break
            try:
                sha1 = sha1_of_download(f["id"], f["name"], full=apply)
            except urllib.error.HTTPError as e:
                # Arquivos recém-enviados podem dar 403 até a moderação do CurseForge liberar.
                print(f"{name}: {f['name']} ({f['id']}) ainda não baixa ({e.code}), tentando o anterior")
                continue
            print(f"{name}: {cur_file} -> {f['name']}")
            changed += 1
            if apply:
                text = re.sub(r'^filename = ".*"', f'filename = "{f["name"]}"', text, flags=re.M)
                text = re.sub(r'^hash = ".*"', f'hash = "{sha1}"', text, flags=re.M)
                text = re.sub(r"file-id = \d+", f"file-id = {f['id']}", text)
                with open(path, "w", encoding="utf-8", newline="\n") as out:
                    out.write(text)
            break
    if apply and changed:
        subprocess.run([sys.executable, os.path.join(ROOT, "tools", "refresh.py")], check=True)
        print("Agora suba o version em pack.toml, faça o commit e o push.")
    elif not apply and changed:
        print("Rode com --apply para atualizar.")


if __name__ == "__main__":
    main()
