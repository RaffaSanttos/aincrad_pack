# Grimal (modpack)

Modpack para Forge 1.20.1 (Forge 47.4.28), no formato [packwiz](https://packwiz.infra.link/). Inclui Epic Fight, MineColonies, MCA, muitos mods de dungeon e os mods próprios: Aincrad Market, Aincrad UI, Epic Vanguard e Epic Arcana.

## Estrutura

- `pack.toml`: nome, versão do pack e versões do Minecraft e do Forge.
- `index.toml`: lista de todos os arquivos com seus hashes. É gerado, então não edite à mão.
- `mods/*.pw.toml`: mods baixados de fora. Cada arquivo guarda de onde o jar vem e o hash dele.
  - Os do Modrinth têm o link direto.
  - Os do CurseForge (MineColonies, Structurize, BlockUI e Domum) têm `mode = "metadata:curseforge"` com o project-id e o file-id. O instalador busca o link na API do CurseForge.
- `mods/*.jar`: mods que não estão em nenhum dos dois sites, entre eles os mods próprios. Ficam no Git como arquivos normais, sem LFS. Com LFS, as URLs raw do GitHub devolvem só o ponteiro, não o jar.
- `config/`: configs dos mods. As configs de cliente têm `preserve = true`: são criadas no primeiro uso e depois não sobrescrevem os seus ajustes.
- `resourcepacks/`: o GrimDark BattlePack em `.zip`.
- `tools/refresh.py`: regenera o `index.toml`. Faz o mesmo que o `packwiz refresh`.
- `tools/update_curseforge.py`: mostra se há versão nova dos mods do CurseForge. Com `--apply`, atualiza os metafiles e roda o refresh. O MineColonies fica sempre no snapshot mais novo.
- `MELHORIAS.md`: lista de melhorias planejadas. Fica fora do index, então não vai para o jogo.

## Jogar (Prism Launcher)

1. No Prism, crie uma instância **Grimal** com Minecraft 1.20.1 e Forge 47.4.28.
2. Coloque o `packwiz-installer-bootstrap.jar` na pasta `minecraft` da instância. Ele está em https://github.com/packwiz/packwiz-installer-bootstrap/releases/latest.
3. Em *Editar instância → Configurações → Comandos personalizados*, use este comando de pré-lançamento:

   ```
   "$INST_JAVA" -jar "$INST_MC_DIR/packwiz-installer-bootstrap.jar" --pack-folder "$INST_MC_DIR" https://raw.githubusercontent.com/RaffaSanttos/aincrad_pack/main/pack.toml
   ```

   O Prism roda esse comando na pasta do launcher, e por isso os caminhos são absolutos.
4. Em *Java*, coloque a memória máxima em 12 GB.

A cada abertura, o instalador baixa o que mudou no pack e apaga o que saiu dele.

## Mudar o pack

1. Adicione, troque ou remova arquivos em `mods/`, `config/` ou `resourcepacks/`.
2. Rode `python tools/refresh.py`.
3. Suba o `version` em `pack.toml`, faça o commit e o push. O jogo só recebe a mudança depois do push.

Para adicionar um mod novo do Modrinth, use `packwiz modrinth add <slug>` se tiver o packwiz instalado. Sem ele, copie o jar para `mods/` e rode o refresh.

O `.gitattributes` tem `* -text`. Isso é obrigatório: os hashes do index são calculados byte a byte, e a conversão de fim de linha os quebraria.
