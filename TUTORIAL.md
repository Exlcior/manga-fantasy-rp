# Open your own Manga & Fantasy RP server

Manga & Fantasy RP is a shared, empty base. You build your server on top of it, it stays yours, and it shows up in the same s&box list as every other Manga & Fantasy RP server.

## How it works

s&box groups servers by game ident. Every server started with the Manga & Fantasy RP ident is therefore listed together.

| Part | Who provides it | What the player gets |
| --- | --- | --- |
| Manga & Fantasy RP base, one empty scene | Manga & Fantasy RP, on the Workshop | Installed automatically, once |
| Your code, menus and rules | You, from your server | Client code only; your server code stays with you |
| Your heavy assets | You, in a Workshop pack | Downloaded automatically by Steam |

A player only downloads the base and the content of the server they join, never the content of the others.

**You need:** your own dedicated server, at home or with the host of your choice. The power it needs depends on your server: players, map, gameplay. For reference, an empty server used 2.4 GB of RAM and about 10 GB of disk in our test.

## 1. Get the base

1. Reserve your universe with Manga & Fantasy RP: one server per universe.
2. Copy this folder, which is the base project, and give your copy your own name.
3. Open the `.sbproj` file in the s&box editor and press Play to check that it works.
4. Change the title, but **keep `Org` and `Ident` exactly as they are**. They put your server in the Manga & Fantasy RP list.

**Never click “Publish” from this project.** It carries the Manga & Fantasy RP ident. Your server does not need to be published.

## 2. Build your server

The base is almost empty on purpose: one scene, a ground and a player who can walk. Add your jobs, economy, combat, menus, map, models and sounds. Want building tools, a spawn menu or weapons? Start from [Facepunch's Sandbox](https://github.com/Facepunch/sbox-public/tree/master/game/addons/sandbox) instead: copy its files into your project and keep our `Org` and `Ident`. Its sounds may not be redistributed. Using an AI assistant? The project includes AGENTS.md, a guide it can read before writing any code; start with the prompt at the end of that file.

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

Players receive your client code as readable text. Put money, random draws, saves, staff rights and keys in files ending in `.Server.cs`. They never leave your server.

`Shop.cs`, sent to the player:

```csharp
public sealed partial class Shop : Component
{
	[Rpc.Host]
	public void Buy( string item ) => BuyOnServer( Rpc.Caller, item );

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
	}
}
```

- Check every request on the server: a player can modify their game and send anything.
- Keep passwords and keys in the server’s data, outside the project.
- This code only runs on a dedicated server. Test it there, not just with Play.
- Models, images and menus can be copied. Your server code cannot.

[s&box documentation on server-side code](https://sbox.game/dev/doc/networking/dedicated-servers/serverside-code.md)

## 4. Send your assets

Put almost everything heavy in a Workshop pack. Files sent by your own server arrive slowly when the player joins from the list.

| Method | Measured on 23 December 2026, one player | For 3 GB |
| --- | --- | --- |
| List, everything sent by the server | 257 MB in 4 min | about 47 min, calculated |
| Server address, everything sent by the server | 3.4 GB in 4 min 04 s | about 3 min 40 s |
| List, heavy assets on the Workshop | 3.1 GB in 57 s | about 1 min |

The test player had a very fast connection. At 100 Mbit/s, expect 4 to 5 minutes for 3 GB on the Workshop.

### Create the pack

1. Create an s&box project of type **addon**, without code, with Manga & Fantasy RP as its target game (`ParentPackage`).
2. Put your assets in a folder with your own name, such as `Assets/myserver/`, so they do not overwrite another pack’s files.
3. Write `myserver/*` in “Resources”, then check the file list before uploading.
4. Publish it as **Unlisted**. The pack does not appear in searches, but players can receive it. Do not use “Private”, which would block them.
5. Note the pack’s number, at the end of its Steam address.
6. On your server, write that number in `config/workshop.json`:

```json
[ 1234567890 ]
```

Players do not need to subscribe. An unlisted pack is not secret: never put code, keys, or assets you have no right to share in it.

## 5. Start the server

Install the dedicated server with [SteamCMD](https://developer.valvesoftware.com/wiki/SteamCMD). Run the same command again to update it:

```bash
steamcmd +login anonymous +app_update 1892930 validate +quit
```

Copy your project, with its compiled files, to the server machine. Then run, on a single line:

**Windows**

```bash
sbox-server.exe +game "C:\myserver\myserver.sbproj" +hostname "My Universe RP" +port 27015 +net_query_port 27016 +net_send_rate 1100 +net_server_download_rate 0
```

**Linux**

```bash
./sbox-server +game /srv/myserver/myserver.sbproj +hostname "My Universe RP" +port 27015 +net_query_port 27016 +net_send_rate 1100 +net_server_download_rate 0
```

Do not add a map after the project path: the server would load that map instead of `start.scene`, and players could not join. Build your map in the scene. On Linux you also need to link `steamclient.so`, as explained in the [s&box documentation](https://sbox.game/dev/doc/networking/dedicated-servers.md).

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
| Very long first join | Too many assets sent by the server: move them to the pack |

## Manga & Fantasy RP rules

- One universe, one server. Yours must be unique.
- Dedicated servers only.
- A server that is not open yet has “[IN DEV]” in its name.
- Do not reuse another server’s assets without their permission.
- You are responsible for the rights to your content and for following [Facepunch’s server guidelines](https://facepunch.com/legal/servers).
- Manga & Fantasy RP removes servers that break these rules from its official list.
