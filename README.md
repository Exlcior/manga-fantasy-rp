# Manga & Fantasy RP: base project

![Four travellers facing their worlds](presentation/banner.jpg)

[s&box page](https://sbox.game/bignoob/manga_fantasy_rp) · [Tutorial](TUTORIAL.md) · [Guide for AI assistants](AGENTS.md) · [Licence](LICENSE)

**The goal: give roleplay a real place on s&box, easy to find and easy to join.** Alone, each new roleplay server is one line lost in the list. Together, they form one category that players can open, browse and come back to.

This project is the shared, empty base that makes it possible. Build your own manga, anime, fantasy or game-inspired world on top of it, start your dedicated server, and it appears under Manga & Fantasy RP in the s&box server list. It is free, open source, and your server stays yours.

## Where to start

- **You want to play:** open Manga & Fantasy RP in the s&box server list and pick a server.
- **You want to open a server:** follow the [tutorial](TUTORIAL.md).
- **You work with an AI assistant:** open this folder with it and paste the prompt at the end of [AGENTS.md](AGENTS.md).
- **You have doubts:** read the [FAQ](FAQ.md).

## What is inside

| File | What it is for |
| --- | --- |
| [TUTORIAL.md](TUTORIAL.md) | Every step, from this folder to an open server |
| [FAQ.md](FAQ.md) | Why it works this way, cost, removal, copies, DMCA |
| [AGENTS.md](AGENTS.md) | A short technical guide and a starting prompt for an AI coding assistant |
| `manga_fantasy_rp.sbproj` | The project to open in the s&box editor |
| `Assets/scenes/start.scene` | The only scene: sun, sky, ground, camera and a player who can walk |
| `Code/Assembly.cs` | The only code file: three `using` lines |

## You have no game to publish

**Your copy of this folder is your server.** Run it on your dedicated server and keep `Org` and `Ident` in the `.sbproj` as they are: they put you in the list. The only game on s&box is the empty base, and it is already online.

When players join, everything downloads by itself:

| What the player gets | Where it comes from |
| --- | --- |
| The empty base | The category's page, once. You have nothing to do |
| Your client code, menus and styles | Your server sends them directly |
| Your models, textures, sounds and other heavy assets | The Workshop addon you create and set on your server. Steam downloads it |
| Compiled assets you left out of the addon | Your server sends them too, but more slowly. Fine for small files |
| Your server code (`.Server.cs`) | Nobody gets it: it never leaves your server |

So the only thing you put online is your assets addon, and a small server can start without one.

## Check it yourself

The base has no gameplay code, makes no web request and reads no player data. The scene only uses components that ship with s&box, and it is a text file you can read.

This covers the base only. Each server adds its own code, written by its own team, and that code is not reviewed here.

## Licence

MIT, see [LICENSE](LICENSE). The scene comes from the project templates in [Facepunch's sbox-public](https://github.com/Facepunch/sbox-public), also under the MIT licence. Keep the `LICENSE` file in your copy.
