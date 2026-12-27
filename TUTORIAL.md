# Open your own Manga & Fantasy RP server

Manga & Fantasy RP is a shared, empty base. You build your server on top of it, it stays yours, and it shows up in the same s&box list as every other Manga & Fantasy RP server.

## How it works

s&box groups servers by game ident. Every server started with the Manga & Fantasy RP ident is therefore listed together.

**You have no game to publish.** The only game on s&box is the empty base, and it is already online. Your copy of the project is your server: you run it on your own machine, and players download what they need when they join.

| What the player gets | Where it comes from |
| --- | --- |
| Manga & Fantasy RP base, one empty scene | The category's page, once. You have nothing to do |
| Your client code, menus and styles | Your server sends them directly |
| Your heavy assets | The Workshop addon you set on your server (step 4). Steam downloads it |
| Compiled assets you left out of the addon | Your server sends them too, but more slowly |
| Your server code (`.Server.cs`) | Nobody gets it: it never leaves your server |

A player only downloads the base and the content of the server they join, never the content of the others.

**You need:** your own dedicated server, at home or with the host of your choice. The power it needs depends on your server: players, map, gameplay. For reference, an empty server used 2.4 GB of RAM and about 10 GB of disk in our test.

## 1. Get the base

1. On the [GitHub page](https://github.com/Exlcior/manga-fantasy-rp), click **Code**, then **Download ZIP**. Extract it and give the folder your server's name.
2. Install s&box from Steam, open its editor, and open the `manga_fantasy_rp.sbproj` file.
3. Press Play. You should walk on a green ground under a blue sky.
4. Change the title if you like, but **keep `Org` and `Ident` exactly as they are**. They put your server in the Manga & Fantasy RP list.

There is nothing to request and nobody to ask: your server appears in the list once it runs.

**Never click “Publish” on this project**, now or later. Your dedicated server runs it straight from the folder, so there is nothing to put online. A game you publish gets its own line in the list, outside this category. The only thing you publish is your assets addon, a second project you create in step 4.

## 2. Build your server

The base is almost empty on purpose: one scene, a ground and a player who can walk. Add your jobs, economy, combat, menus, map, models and sounds.

**With an AI assistant:** open the project folder with it and paste the prompt at the end of [AGENTS.md](AGENTS.md). That file tells it the rules, the tools and how to test.

**With building tools, a spawn menu or weapons:** start from [Facepunch's Sandbox](https://github.com/Facepunch/sbox-public/tree/master/game/addons/sandbox) instead: copy its files into your project and keep our `Org` and `Ident`. Its sounds may not be redistributed.

A dedicated server only sends some files to players:

| File | Sent? | What to do |
| --- | --- | --- |
| Compiled models, materials, sounds and scenes (`_c`) | Yes | Nothing |
| `.scss` styles, `.ttf` fonts | Yes | Nothing |
| `.png`, `.jpg`, `.svg` images | No | Turn them into compiled textures |
| `.json`, `.bin`, `.txt` data | No | Give them a name ending in `_c`, such as `prices.json_c`, and read that name in your code |
| Other fonts | No | Convert them to `.ttf` |

The project’s “Resources” list does not change this: a dedicated server ignores it. Everything shows up on your own PC because the files are already there. Only a player without your project sees what is missing.

## 3. Protect your code

As in Garry's Mod or nanos world, players receive your client code, and here they can read it as text. Put money, random draws, saves and staff rights in files ending in `.Server.cs`. They never leave your server.

`Shop.cs`, sent to the player:

```csharp
public sealed partial class Shop : Component
{
	[Rpc.Host]
	public void Buy( string item )
	{
		BuyOnServer( Rpc.Caller, item );
	}

	static partial void BuyOnServer( Connection caller, string item );
}
```

`Shop.Server.cs`, which stays on the server:

```csharp
public sealed partial class Shop
{
	static partial void BuyOnServer( Connection caller, string item )
	{
		// Check the player, the price and the money here.
		// Always use caller to know who is asking.
	}
}
```

- Check every request on the server: a player can modify their game and send anything.
- Keep passwords and keys in the server’s data, outside the project.
- This code only runs on a dedicated server. Test it there, not just with Play.
- Models, images and menus can be copied. Your server code cannot.

[s&box documentation on server-side code](https://sbox.game/dev/doc/networking/dedicated-servers/serverside-code.md)

## 4. Put your assets on the Workshop

Your server can send its files to players itself, but slowly. Put your heavy assets in a Workshop addon instead: Steam sends it, and players do not need to subscribe.

### Why not leave everything on the server?

- **Speed.** From the list, a player receives about 1 MB per second from your server. Steam uses their full connection.
- **Your bandwidth.** Without an addon, your server sends every file to every new player.
- **Restarts.** In our test, players kept the addon after a server restart, but downloaded the server's own files again.

| Method | Measured on 23 December 2026, one player | For 3 GB |
| --- | --- | --- |
| List, everything sent by the server | 257 MB in 4 min | about 47 min, calculated |
| Server address, everything sent by the server | 3.4 GB in 4 min 04 s | about 3 min 40 s |
| List, heavy assets on the Workshop | 3.1 GB in 57 s | about 1 min |

The test player had a very fast connection. At 100 Mbit/s, expect 4 to 5 minutes for 3 GB on the Workshop.

### What goes where

| Content | Where | Published? |
| --- | --- | --- |
| Models, textures, sounds, animations | Your addon | Yes, as Unlisted |
| Client code, menus, styles, scenes, a few small assets | Your server's project | No, your server sends them |
| Server code (`.Server.cs`), keys, saves | Your server only | No, nobody receives them |

A small server can start without an addon: 100 MB sent by the server takes about a minute and a half.

### Step by step

1. In the s&box editor, create a **new project** of type **addon**, next to your server's project. Choose Manga & Fantasy RP as its target game (`ParentPackage`). Do not put any code in it.
2. Put your assets in a folder with your own name, such as `Assets/myserver/`, so they do not overwrite another addon’s files.
3. Write `myserver/*` in “Resources”, then check the file list before uploading.
4. **Check which project is open.** It must be the addon, not your server.
5. Publish it as **Unlisted**. It does not appear in searches, but players can receive it. Do not use “Private”, which would block them.
6. Note the addon’s number, at the end of its Steam address.
7. In the server's folder, the one that contains `sbox-server`, write that number in `config/workshop.json`:

```json
[ 1234567890 ]
```

8. In the copy of your project that goes on the server, remove the assets that are now in the addon. Otherwise, your server also sends every copy that differs from the addon's.

To change your assets later, publish the addon again. To change your code, update the project on the server and restart it: nothing to publish.

An unlisted addon is not secret: never put code, keys, or assets you have no right to share in it.

## 5. Start the server

Install the dedicated server with [SteamCMD](https://developer.valvesoftware.com/wiki/SteamCMD). Run the same command again to update it:

```bash
steamcmd +login anonymous +app_update 1892930 validate +quit
```

This creates a folder named `sbox dedicated server` inside SteamCMD's `steamapps/common`.

Copy your project folder from the PC where you opened it in the editor, so that it includes the compiled files (`_c`). A fresh download from GitHub does not have them. Then, from the `sbox dedicated server` folder, run on a single line:

**Windows**

```bash
sbox-server.exe +game "C:\myserver\manga_fantasy_rp.sbproj" +hostname "My Universe RP" +port 27015 +net_query_port 27016 +net_send_rate 1100 +net_server_download_rate 0
```

**Linux**

```bash
./sbox-server +game /srv/myserver/manga_fantasy_rp.sbproj +hostname "My Universe RP" +port 27015 +net_query_port 27016 +net_send_rate 1100 +net_server_download_rate 0
```

Do not add a map after the project path: the server would load that map instead of `start.scene`, and players could not join. Build your map in the scene.

The server also needs Steam's client files. On Windows, installing Steam is enough. On Linux, or on Windows without Steam, follow the part about the Steam client in the [s&box documentation](https://sbox.game/dev/doc/networking/dedicated-servers.md).

| Setting | What it does |
| --- | --- |
| `+net_send_rate 1100` | Best speed measured from the list. The default value loses many packets |
| `+net_server_download_rate 0` | Removes the sending limit shared between players |
| `+net_game_server_token` | Gives the server a fixed Steam identity. Create the token on [Steam](https://steamcommunity.com/dev/managegameservers) and keep it secret. It should save players from downloading everything again after a restart; not tested yet |
| `+sv_password` | Closes the server during development; it should stay visible, with a padlock |
| `+net_hide_address 0` | Allows joining directly by address, which is faster but shows the server’s IP |

- **From the list**, the connection goes through Steam’s relay. No port should need opening, but this is still to be confirmed.
- **By address**, open the game’s UDP port. The player types `connect address:27015` in the console.
- Never use `+net_allow_local 1` on a public server: players’ Steam identity is then no longer checked.

## 6. Check before opening

Ask someone who does not have your project on their PC to join.

- [ ] The server appears under Manga & Fantasy RP in the list.
- [ ] The player joins without installing anything by hand.
- [ ] Images, data and the map all show up.
- [ ] The server log says “Workshop complete”, with no failure.
- [ ] Joining a second time downloads nothing.
- [ ] A word placed in a `.Server.cs` file cannot be found on the player’s side.

| Problem | Likely cause |
| --- | --- |
| “Package … wasn’t found” | `Org` or `Ident` was changed, or the base is not published |
| The server is not under Manga & Fantasy RP | `Org` or `Ident` was changed |
| Missing images or data | Files not compiled, see step 2 |
| A file is missing on Linux only | The file name and the code use different capital letters |
| Very long first join | Too many assets sent by the server: move them to the addon (step 4) |

## Keep the category pleasant for players

Nobody approves or removes servers here. These habits are what make the list worth opening:

- Bring your own world. Several servers can share a theme, but copies help nobody.
- Put “[IN DEV]” in the name while your server is not open yet, or close it with a password.
- Say in the name or description which language you play in.
- Do not reuse another server’s assets without permission.

Two things are not optional: you are responsible for the rights to your content, and [Facepunch’s server guidelines](https://facepunch.com/legal/servers) apply to every server. Facepunch can delist a server that breaks them.
