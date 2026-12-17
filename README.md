# Aincrad (modpack)

Modpack Forge 1.20.1 (Forge 47.4.28) no formato [packwiz](https://packwiz.infra.link/). Ele inclui Epic Fight, MineColonies, MCA, dungeons e os mods próprios (Epic Vanguard, Aincrad Market, Aincrad UI e Epic Arcana).

## Estrutura

- `pack.toml`: nome, versão do pack, versões do Minecraft e do Forge.
- `index.toml`: lista de todos os arquivos com hash. É gerado, não edite à mão.
- `mods/*.pw.toml`: mods baixados do Modrinth. Cada arquivo guarda o link e o hash do jar.
- `mods/*.jar`: mods que não estão no Modrinth, entre eles os mods próprios. Ficam no Git via LFS.
- `config/`: configs dos mods. As configs de cliente têm `preserve = true`: são criadas na primeira vez e depois não sobrescrevem os seus ajustes.
- `resourcepacks/`: GrimDark BattlePack em `.zip`.
- `tools/refresh.py`: regenera o `index.toml`. Faz o mesmo que `packwiz refresh`.

## Jogar (launcher oficial)

1. No Minecraft Launcher, crie uma instalação **Aincrad**:
   - versão `1.20.1-forge-47.4.28`;
   - diretório do jogo `%USERPROFILE%\Games\Aincrad`;
   - argumentos JVM começando com `-Xmx12G`.
2. Coloque o `packwiz-installer-bootstrap.jar` em `tools/`. Ele está em https://github.com/packwiz/packwiz-installer-bootstrap/releases/latest.
3. Abra o jogo sempre pelo `sincronizar-e-jogar.bat`. Ele baixa o que mudou no pack e depois abre o launcher.

Numa máquina nova, instale o Forge 47.4.28 antes, com o instalador oficial.

## Mudar o pack

1. Adicione, troque ou remova arquivos em `mods/`, `config/` ou `resourcepacks/`.
2. Rode `python tools/refresh.py`.
3. Suba o `version` em `pack.toml` e faça commit.

Mod do Modrinth novo: com o packwiz instalado, use `packwiz modrinth add <slug>`. Sem ele, copie o jar para `mods/` e rode o refresh.
