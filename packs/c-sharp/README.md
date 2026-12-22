# C# for Red

C# syntax highlighting, .NET project detection, and C# language server integration.

## Install

The grammar runs native code in Red. If you trust the release, install and approve it in one step.

```shell
red plugin install --catalog c-sharp-language --trust-native-grammars
```

On Red builds with language tools, `red language tools c-sharp` shows setup options from [red-tools.toml](red-tools.toml). Older builds can use tools on `PATH`.

Syntax highlighting works without the optional `csharp-ls` language server.

The optional [CSharpier](https://csharpier.com/docs/CLI) formatter is launched through `dotnet` and receives the document on standard input. Install CSharpier as a global or local .NET tool so `dotnet csharpier` is available. Use `Space f` to format or enable `formatting.on_save` to run it before writes.

To try a local build you trust, run these commands from the repository root.

```shell
python3 scripts/build_grammar.py c-sharp
red plugin install --path packs/c-sharp --trust-native-grammars
red packs/c-sharp/example/Program.cs
```

## Grammar provenance

- Upstream: <https://github.com/tree-sitter/tree-sitter-c-sharp>
- Immutable grammar revision: `485f0bae0274ac9114797fc10db6f7034e4086e3`
- Grammar license: `MIT`
- Source: pinned Arborium grammar and highlighting queries

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for complete attributions.
