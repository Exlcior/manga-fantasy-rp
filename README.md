# Manga & Fantasy RP: base project

![Four travellers facing their worlds](presentation/banner.jpg)

[s&box page](https://sbox.game/bignoob/manga_fantasy_rp) · [Tutorial](TUTORIAL.md) · [Guide for AI assistants](AGENTS.md) · [Licence](LICENSE)

An empty base for roleplay servers set in manga, anime, fantasy or game universes. Copy this folder, build your own gamemode on top, and start your dedicated server: it appears under Manga & Fantasy RP in the s&box server list.

| File | What it is for |
| --- | --- |
| [TUTORIAL.md](TUTORIAL.md) | Every step, from this folder to an open server |
| [FAQ.md](FAQ.md) | Why it works this way, cost, removal, copies, DMCA |
| [AGENTS.md](AGENTS.md) | Rules and a starting prompt for an AI coding assistant |
| `manga_fantasy_rp.sbproj` | The project to open in the s&box editor |
| `Assets/scenes/start.scene` | The only scene: sun, sky, ground, camera and a player who can walk |
| `Code/Assembly.cs` | The only code file: three `using` lines |

## Two rules to remember

1. Keep `Org` and `Ident` in the `.sbproj` as they are. They put your server in the list.
2. Never publish this project. Only your asset packs get published, as separate addon projects.

## Check it yourself

The base has no gameplay code, makes no web request and reads no player data. The scene only uses components that ship with s&box, and it is a text file you can read.

This covers the base only. Each server adds its own code, written by its own team, and that code is not reviewed here.

## Licence

MIT, see [LICENSE](LICENSE). The scene comes from the project templates in [Facepunch's sbox-public](https://github.com/Facepunch/sbox-public), also under the MIT licence. Keep the `LICENSE` file in your copy.
