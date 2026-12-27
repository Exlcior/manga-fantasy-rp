# AGENTS.md: building a Manga & Fantasy RP server with an AI assistant

Instructions for AI coding agents (Claude Code, Codex, Cursor and others) working in this project.
People: read the tutorial first, then open this folder with your assistant and paste the prompt at the end.

## What this project is

- An almost empty s&box game project: one scene (`Assets/scenes/start.scene`), a ground, a walking player and no gameplay code. You build everything else in C# and Razor.
- It becomes **one** dedicated server listed under Manga & Fantasy RP in the s&box server list.
- Every Manga & Fantasy RP server shares the same `Org` and `Ident`. That shared ident is what groups them.
- The owner may change everything else: jobs, economy, combat, UI, map, models, sounds.

## Hard rules

1. Never change `Org` or `Ident` in the `.sbproj`. The server would leave the Manga & Fantasy RP list.
2. Never publish this project. It carries the ident of the shared base. Only content packs get published, as separate addon projects, and only after the owner says yes.
3. Never put a key, password, token or database address in the project or in a pack. Read them from the server's data folder at runtime.
4. Never trust the client. The server checks who is asking, whether they may, the price, the distance and the cooldown.
5. Put private logic in `*.Server.cs`. Everything else is sent to players as readable text.
6. Do not add assets, names or music the owner has no right to use. Ask when unsure.
7. Do not copy code or assets from another Manga & Fantasy RP server.
8. Do not delete or overwrite player saves. Back them up before changing their format.
9. Never use `+net_allow_local 1` on a public server. It turns off the Steam identity check.

## What reaches the player

| Content | Sent by the server? |
| --- | --- |
| `.cs` and `.razor`, except server-only code | Yes, as text |
| `*.Server.cs` and `#if SERVER` blocks | No |
| Compiled assets ending in `_c`, `.scss`, `.ttf` | Yes |
| `.png`, `.jpg`, `.svg`, `.json`, `.bin`, `.txt`, `.otf` | **No** |
| Files listed in the server's Workshop packs | Yes, through Steam |

- A dedicated server ignores `Resources` in the `.sbproj`.
- Turn raw images into compiled textures. Give raw data a name ending in `_c`, such as `prices.json_c`, and load that exact name.
- File names are case-sensitive on Linux. Use lowercase paths everywhere.
- Files sent directly from the server list arrive at about 1 MB/s. Keep them small and put heavy assets in a pack.

## Server-only code

`SERVER` is defined only on a dedicated server. Code in `*.Server.cs` does not exist in the editor's Play mode, so shared code must compile without it. A `partial` method with no body on the client is one way:

```csharp
// Shop.cs: sent to players
public sealed partial class Shop : Component
{
	[Rpc.Host]
	public void Buy( string item ) => BuyOnServer( Rpc.Caller, item );

	static partial void BuyOnServer( Connection caller, string item );
}
```

```csharp
// Shop.Server.cs: stays on the server
public sealed partial class Shop
{
	static partial void BuyOnServer( Connection caller, string item )
	{
		// 1. Find the player from caller, never from an argument.
		// 2. Look up the price on the server.
		// 3. Check money, distance and cooldown.
		// 4. Apply the change once, then save.
	}
}
```

- `partial void` methods return nothing. Send results back with a separate RPC or a synced property.
- Mark RPCs that only the server may send with `NetFlags.HostOnly`.
- Mark requests that only the object's owner may send with `NetFlags.OwnerOnly`, or compare `Rpc.Caller` yourself.
- Give each purchase a unique id so that a repeated request is not paid twice.
- Client-side data is stored per ident, so all Manga & Fantasy RP servers share it. Prefix local files and settings with your server's name, and never trust what you read there.

## Workshop packs

- A pack is a separate s&box project of type `addon`, with no code, whose `ParentPackage` is the Manga & Fantasy RP ident.
- Put its files under one folder named after the server, such as `Assets/myserver/`.
- List them in `Resources` and check the file list before uploading.
- The owner publishes it as **Unlisted**, never Private.
- List the pack ids in `config/workshop.json` on the server, for example `[ 1234567890 ]`.
- Keep a full local copy of every pack.
- After moving a file to a pack, remove it from the server project, or the server will still send it.

## Working method

1. Read this file, the `.sbproj` and the existing code before changing anything.
2. Ask the owner for the server's universe, language and the first feature. Then propose a short plan.
3. Work in small steps. After each one, compile and fix every error before going on.
4. Check s&box APIs in the [official documentation](https://sbox.game/dev/doc) or the [engine source](https://github.com/Facepunch/sbox-public). Do not guess: the API changes often, and standard .NET calls may be blocked by the sandbox.
5. Put each feature in its own folder: shared code, server code, UI.
6. Test in Play for visuals and on a local dedicated server for rules.
7. Say clearly what was tested, what was not, and what the owner must do by hand.

## Starting a server

Windows, on one line:

```bash
sbox-server.exe +game "C:\myserver\myserver.sbproj" +hostname "My Universe RP" +port 27015 +net_query_port 27016 +net_send_rate 1100 +net_server_download_rate 0
```

On Linux, use `./sbox-server` and a Linux path. Keep the `+net_game_server_token` value out of the project and out of any shared log.

## Done means

- [ ] It compiles with no error in the editor and on the dedicated server.
- [ ] The server appears under Manga & Fantasy RP in the list.
- [ ] Someone **without the project on their PC** joins and sees the images, data, map and menus.
- [ ] A test word placed in a `.Server.cs` file cannot be found in what that player received.
- [ ] Forged or repeated requests give no money, items or rights.
- [ ] A restart keeps every save.

Testing only on the developer's PC hides missing files, because they are already there.

## Prompt to start with

```text
Read AGENTS.md and the project, then help me build my Manga & Fantasy RP server.
My universe: <name>. Language: <language>. First feature: <feature>.
Start by telling me what already exists and propose a plan in small steps.
Keep Org and Ident unchanged, keep private rules in .Server.cs files,
and ask me before anything that is published, deleted or paid for.
```
