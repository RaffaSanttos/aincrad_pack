# Melhorias do modpack Grimal

Revisão de 2026-12-17, feita sobre o Grimal 0.4.1 (64 mods) e a instância "Grimal" do Prism.

## 🔴 Quebrado ou inconsistente

- [x] **1. ~~Adicionar o Pufferfish's Skills~~: não é preciso.** Desde a 0.6.0, as árvores são do próprio Market (`data/aincradmarket/skill_trees/`). Ele só usa o *Pufferfish's Attributes*, e esse já está no pack.
- [x] **2. Remover o jar que sobrou na instância.** O `morevillagers-forge-1.20.1-5.0.0.jar` está na pasta de mods do Prism, mas não está no pack. O packwiz não remove arquivos que ele mesmo não instalou.
- [x] **3. Apagar as configs órfãs** de mods que não estão mais no pack:
  - `config/experienceobelisk-common.toml`
  - `config/grimal-common.toml` e `config/grimal-client.toml` (do Martelo de Trituração)
  - `config/morevillagers-common.toml`
- [x] **4. Atualizar a documentação.**
  - O README ainda fala em "Aincrad", LFS e launcher oficial. O certo agora é Grimal, Prism e jars sem LFS.
  - O `sincronizar-e-jogar.bat` ainda aponta para um `file:///` local. Ele deve usar a URL do GitHub ou ser removido.

## 🟠 Manutenção do repositório

- [x] **5. Parar de aumentar o `.git`, que já tem 441 MB.** Feito na 0.4.3.
  - MineColonies, Structurize, BlockUI e Domum viraram metafiles do CurseForge. Os 4 permitem distribuição por terceiros, e o packwiz-installer baixou todos no teste.
  - `tools/update_curseforge.py` atualiza esses mods para a versão mais nova.
  - Ainda ficam no Git o slu (97 MB), o castle_in_the_sky, o darkloot e os mods próprios.
  - Os 441 MB que já estão no histórico só somem reescrevendo o histórico e fazendo force push. Isso ainda não foi feito.
- [x] **6. ~~Checar o index automaticamente no push~~: descartado, porque não há Actions.** Uma GitHub Action roda o `tools/refresh.py` e falha se o `index.toml` estiver fora de sincronia. Assim um pack com hash errado nunca chega ao Prism.
- [x] **7. MineColonies sempre na versão mais nova.** O Colony Fixes ficou de lado, então o MineColonies não fica mais preso no 1278. A 0.4.3 já usa o snapshot 1330. Para atualizar de novo, rode `python tools/update_curseforge.py --apply`.

## 🟡 Desempenho

- [ ] **8. Chunky** para pré-gerar o mundo. Com tantos mods de estrutura e dungeon, a geração de chunks deve ser o principal motivo de travadas.
- [ ] **9. Spark**, um profiler para descobrir o que causa lag, em vez de adivinhar.
- [ ] **10. Clumps e Canary.**
  - Clumps junta orbes de XP.
  - Canary é o port do Lithium para Forge.
  - Os dois são ganhos baratos de desempenho.

## 🟢 Qualidade de vida

- [ ] **11. Backups automáticos** com Simple Backups ou FTB Backups 2. Com mods próprios em desenvolvimento, um backup do save evita perder o mundo.
- [ ] **12. AppleSkin, Mouse Tweaks e um organizador de inventário** (Inventory Profiles Next).
- [ ] **13. Guia de progressão no Patchouli**, que já está no pack. Seria um livro inicial explicando LV, atributos, Col, Mercado e Vanguard.

## 🔵 Gameplay e mods próprios

- [ ] **14. Decidir sobre o Just Leveling.** Ele ficou no pack para comparar com a tela de atributos do Aincrad Market. Se o Market ganhou, tirar o Just Leveling acaba com os dois sistemas de atributos rodando ao mesmo tempo. Antes de remover, o Market precisa cobrir as habilidades da [lista abaixo](#habilidades-do-just-leveling-a-cobrir). Hoje faltam 11 e outras 8 existem só de forma parecida. Os requisitos de atributo que o Just Leveling põe nos itens (ex.: "Defense 4, Constitution 4") também somem junto com ele.
- [ ] **15. Col nos baús das estruturas.** Hoje as moedas só caem de mobs. Uma loot table do Market poderia colocar moedas nos baús das dungeons.
- [ ] **16. Modelos do GrimDark como armas de verdade** em um dos mods próprios. Esse é o plano que já estava guardado.
- [ ] **17. GameTests do Epic Vanguard no modo Col** (com o Market instalado). Hoje nenhum teste cobre isso.

## Ordem sugerida

1. Itens 8 e 11, porque ajudam desde já e não mexem em nada que existe.
2. O resto, conforme a vontade.

## Habilidades do Just Leveling a cobrir

Lista das habilidades que o Just Leveling oferece, comparada com o Aincrad Market 0.6 (atributos, árvores e Unique Skills). Serve de checklist para o item 14.

Legenda: ✅ o Market já tem · 🟡 tem algo parecido, mas diferente · ❌ falta

### Ataque

- ✅ Ataque físico → Força (dano corpo a corpo)
- 🟡 Knockback do seu ataque → Força dá impacto do Epic Fight (atordoa), não o empurrão vanilla
- 🟡 Arma de uma mão dá mais dano → Espadachim dá dano por tipo de arma (espada, machado), não por "uma mão"
- 🟡 Matar um inimigo dá Força I por 3 s → Death Harvest do Epic Fight (o abate fortalece o próximo golpe)
- 🟡 Abaixo de 30% de vida, todo ataque é crítico → Fúria Berserker (abaixo de 40%: mais dano) e Execução; não força o crítico

### Constituição

- ✅ Resistência a knockback → Vitalidade e Guardião
- ✅ Vida máxima → Vigor
- ❌ Respirar 1,5× mais tempo debaixo d'água
- ❌ Projétil de shulker não faz mais levitar
- 🟡 Todo efeito ruim dura 50% menos → Estômago de Ferro só anula Fome e Náusea

### Destreza

- ✅ Velocidade de movimento → Andarilho
- ✅ Dano de flechas → Atirador, Tiro na Cabeça, Olho de Águia
- ❌ Dar dano com arco dá Velocidade II por 3 s
- 🟡 Visão noturna → Visão de Caverna, só no escuro e abaixo do nível do mar

### Defesa

- ✅ Parte do dano recebido é negada → Pele de Diamante e resistência das árvores
- ❌ Andar na neve sem afundar
- ✅ Depois de levar dano, o próximo ataque dá +50% por alguns segundos, com recarga → Contra-ataque
- 🟡 Resistência II permanente e +2 de armadura agachado → Pele de Diamante reduz dano, mas não há bônus ao agachar

### Agilidade e comércio

- ✅ Velocidade de ataque → Destreza
- ❌ Distância para acertar um ataque aumentada
- ✅ 20% de desconto em todas as compras → Pechincha (no mercado de Col, não com aldeões)
- ❌ Toda poção que tomar ganha +1 de nível

### Ofício

- ✅ Velocidade de quebrar blocos → Ofício, Artesão, Fervor de Minerador
- ❌ Distância para quebrar um bloco aumentada
- ❌ Craftar devolve alguns itens (chance de 1/8)
- 🟡 Quebrar terra tem 1/500 de chance de dar um tesouro → Caçador de Tesouros vale só para minério

### Magia

- ❌ Poções benéficas duram mais
- ❌ Teleporte por pérola do ender não dá mais dano
- ✅ Matar uma entidade dá 1 coração → Coração de Leão (coração de absorção por abate)
- ❌ Acessar o baú do ender pelo inventário. Ideia: dar ao Cristal de Armazém uma pasta "Baú do Ender", em vez de um atalho separado

### Sorte

- ✅ Chance de crítico aumentada → Destreza
- ✅ Sorte do jogo → Sorte
- ✅ Chance de 1/10 do mob largar o loot em dobro → Drop da Sorte (um item a mais, não o loot inteiro em dobro)

**Resumo:** 14 ✅, 8 🟡, 11 ❌. As 11 que faltam cabem como novas Unique Skills no Market. Várias são simples: ar debaixo d'água, imunidade à levitação, neve, pérola do ender, duração de poções e alcance.
