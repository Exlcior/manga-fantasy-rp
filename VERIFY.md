# Check that the published package is this code

You don't have to trust us. s&box lets anyone download what was published, and this page shows how to compare it with this repository, file by file.

## The quick check

You need [Python](https://www.python.org/downloads/) 3.8 or newer. The script is short, needs nothing else, and only reads.

```
git clone https://github.com/Exlcior/manga-fantasy-rp
cd manga-fantasy-rp
python tools/verify.py
```

It downloads the live revision from Facepunch's servers and compares its code with the `Code` folder.

## The full check, with the scene and settings

Those files come through the Steam Workshop. Join any server of the category once, and Steam puts them on your PC. Then give that folder to the script:

```
python tools/verify.py --steam "C:\Program Files (x86)\Steam\steamapps\workshop\content\590830\3861885390"
```

If Steam is installed elsewhere, only the start of the path changes. As long as the package is hidden, Steam only gives it to its owner, so only the quick check works for everyone else.

Each line says `OK` or `DIFF`. A file that was published but isn't in this repository is a `DIFF` too.

## Without the script

1. Open the [list of revisions](https://public.facepunch.com/sbox/package/versions/2/bignoob.manga_fantasy_rp), then the [files of the live one](https://public.facepunch.com/sbox/package/manifest/1/bignoob.manga_fantasy_rp).
2. Download the address ending in `.cll`. It is the C# source, compressed with gzip: open it with 7-Zip, then with a text editor.
3. Compare it with the `Code` folder. The extra `__compiler_extra.cs` is written by s&box and only holds names and versions.

## Older revisions

Each published revision has a Git tag with its number, such as `revision-483712`. Compare it with the code it was made from:

```
git worktree add ../published revision-483712
python tools/verify.py --revision 483712 --repo ../published
```

The very first revision, 482567, was a copy of Facepunch's Sandbox game. The empty base replaced it, so it has no tag here.

## What this proves, and what it doesn't

**It proves** that the package holds the code, scene and settings you can read here, and nothing else.

**It doesn't prove anything about a server.** Each server adds its own code and content on top of this base, and that part belongs to its owner. s&box runs all game code in its own sandbox, whoever wrote it.

**It relies on Facepunch and Steam** to send players the same files they send you. Facepunch also compiles the code on its side, and this check compares the source, not that compiled copy.
