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
| [VERIFY.md](VERIFY.md) | Check yourself that the published package is this code |
| [AGENTS.md](AGENTS.md) | A short technical guide and a starting prompt for an AI coding assistant |
| `manga_fantasy_rp.sbproj` | The project to open in the s&box editor |
| `Assets/scenes/start.scene` | The only scene: sun, sky, ground, camera and a player who can walk |
| `Code/Assembly.cs` | The only code file: three `using` lines |

## Publish your assets, not your server

| In the s&box editor | Publish it? | Why |
| --- | --- | --- |
| This project, with your code: **your server** | **No** | Your dedicated server runs it straight from the folder. A game you publish gets its own line in the list, outside this category |
| A second project, of type **addon**, with your models, textures and sounds | **Yes**, as Unlisted | Steam sends it to your players, much faster than your server can |

1. Build your server in this project. Keep `Org` and `Ident` as they are and leave the **Publish** button alone.
2. Create the addon project, put your heavy assets in it, and publish that one.
3. Write the addon's number in your server's settings.
4. Start your server with this project. Players receive your client code from it, and your addon from Steam, without installing anything by hand.

**Why not send everything from the server?** In our test, a player joining from the list received about 1 MB per second from the server. 3 GB would take about 47 minutes that way, against about 1 minute through the Workshop on a very fast connection. Small files are fine on the server. Step 4 of the [tutorial](TUTORIAL.md) has the details.

## Check it yourself

The base has no gameplay code, makes no web request and reads no player data. The scene only uses components that ship with s&box, and it is a text file you can read.

This covers the base only. Each server adds its own code, written by its own team, and that code is not reviewed here.

## Licence

MIT, see [LICENSE](LICENSE). The scene comes from the project templates in [Facepunch's sbox-public](https://github.com/Facepunch/sbox-public), also under the MIT licence. Keep the `LICENSE` file in your copy.
