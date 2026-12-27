# AGENTS.md

Guide for AI coding agents. This file is enough to start coding. Open [TUTORIAL.md](TUTORIAL.md) only for the step you need: assets addon (4), server install and options (5), opening checks (6).

## Project

- An empty s&box game (C#, Razor, `GameObject`/`Component` scenes; **not Unity**) that becomes one dedicated roleplay server.
- Servers sharing this `Org` + `Ident` appear together in the s&box server list. That is the only purpose of the base; the owner designs everything else.
- `Assets/scenes/start.scene`, the startup scene, contains `Sun`, `2D Skybox`, `Ground`, `Camera`, `Network` and `Player`.
- `Network` holds a `NetworkHelper`. When a client connects, it clones the disabled `Player` object at a `SpawnPoint` (or at itself) and gives the client ownership. To add player features, put components on `Player`.
- `Code/Assembly.cs` only holds global usings. There is no other code.

## Hard rules

1. Keep `Org` and `Ident` in the `.sbproj`. Changing them removes the server from the list.
2. Never publish this project: it is the owner's server, run from its folder by the dedicated server, which sends the client code to players. Only heavy assets go online, in a separate `addon` project published as Unlisted, after the owner agrees.
3. No key, password or token in the project or the addon: clients can read both. Load them on the server with `FileSystem.Data`.
4. The client is untrusted. The server checks identity, rights, price, distance and cooldown for every request.
5. Private logic goes in `*.Server.cs`. All other code reaches players as readable text.
6. Use only assets, names and music the owner has the rights to. Never copy another server's.
7. Back up saves before changing their format. Never delete them.
8. Ask before anything that publishes, deletes or costs money.

## Tools

`sbox-cli` ships with s&box, in `<engine>/bin/managed/`, and drives the open editor: scenes, compile results, console, Play, screenshots.

- Run `sbox-cli --skill sbox-cli` once and follow it.
- Edit scenes and prefabs through it, not as raw JSON.
- After each code change, wait for the compile, then read `compile_status`.
- API reference: `Sandbox.Engine.xml` in the same folder (search it, do not read it whole), then the [docs](https://sbox.game/dev/doc) and the [engine source](https://github.com/Facepunch/sbox-public). Do not guess an API; the sandbox also blocks many .NET calls.

## Server-only code

`SERVER` is defined only on a dedicated server, and `*.Server.cs` files are wrapped in `#if SERVER`. The editor's Play mode has neither, so shared code must compile without them. Pattern, checked with the s&box code generator on both sides:

```csharp
// Shop.cs: sent to players. Put this component on a networked object.
public sealed partial class Shop : Component
{
	[Rpc.Host]
	public void Buy( string item )
	{
		BuyOnServer( Rpc.Caller, item );
	}

	static partial void BuyOnServer( Connection caller, string item );
}

// Wallet.cs: sent to players. On the Player object; only the server can change Money.
public sealed class Wallet : Component
{
	[Sync( SyncFlags.FromHost )] public int Money { get; set; }
}

// Shop.Server.cs: never sent
public sealed partial class Shop
{
	static readonly Dictionary<string, int> Prices = new() { ["bread"] = 5 };

	static partial void BuyOnServer( Connection caller, string item )
	{
		if ( !Prices.TryGetValue( item, out var price ) ) return;

		var wallet = Game.ActiveScene.GetAllComponents<Wallet>()
			.FirstOrDefault( x => x.Network.Owner == caller );

		if ( wallet is null || wallet.Money < price ) return;

		wallet.Money -= price;
		FileSystem.Data.WriteJson( $"wallet_{caller.SteamId}.json", wallet.Money );
	}
}
```

- Identify the player from `Rpc.Caller`, never from an argument.
- To answer the client, use a synced property or an RPC marked `NetFlags.HostOnly`.
- `NetFlags.OwnerOnly` limits an RPC to the object's owner.
- `FileSystem.Data` is per ident. On the server it holds your saves. On a client it is **shared by every server in this list**: prefix file names and never trust the content.

## What reaches players

| Sent by the server | Not sent |
| --- | --- |
| `.cs` and `.razor`, minus server-only code | `*.Server.cs`, `#if SERVER` blocks |
| `*_c` (compiled assets), `.scss`, `.ttf` | `.png` `.jpg` `.svg` `.json` `.bin` `.txt` `.otf` |

- The `Resources` list of the `.sbproj` does not change this on a dedicated server.
- Compile images to textures. Name data files `prices.json_c` and load that exact name.
- Use lowercase paths: Linux is case-sensitive.
- Files sent by the server arrive at about 1 MB/s for a player joining from the list. Move heavy assets to a Workshop addon listed in the server's `config/workshop.json`, then remove them from the project.
- Git ignores `*_c` files, so a fresh clone has no compiled assets. Copy the server from a compiled project.

## Workflow

1. Read the `.sbproj` and `Code/`, then ask for the universe, the language and the first feature if they are missing.
2. Propose a short plan. Build one feature at a time, each in its own folder under `Code/`.
3. After each step: compile with no error, then test in Play for movement and visuals.
4. Test the rules on a local dedicated server, because `.Server.cs` does not run in Play. Start it with the command in tutorial step 5 plus `+net_allow_local 1`, then type `connect local` in the game console. Never use that option on a public server.
5. Report what you tested, what you did not, and what the owner must do.

A feature is done when:

- it compiles in the editor and on the dedicated server;
- forged or repeated requests give nothing;
- saves survive a restart;
- someone **without the project on their PC** sees every image, sound and menu. The developer's own PC hides missing files.

## Prompt to start with

```text
Read AGENTS.md, then help me build my Manga & Fantasy RP server.
Universe: <name>. Language: <language>. First feature: <feature>.
Tell me what already exists, then propose a plan in small steps.
```
