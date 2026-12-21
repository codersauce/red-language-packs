# JSON for Red

JSON and JSONC syntax highlighting and JSON language server integration.

## Install

The grammar runs native code in Red. If you trust the release, install and approve it in one step.

```shell
red plugin install --catalog json-language --trust-native-grammars
```

On Red builds with language tools, `red language tools json` shows setup options from [red-tools.toml](red-tools.toml). Older builds can use tools on `PATH`.

Syntax highlighting works without the optional `vscode-json-language-server` language server.

The optional [Prettier](https://prettier.io/docs/cli/) formatter is launched through `prettier` and receives the document on standard input. Install Prettier locally or globally so `prettier` is available. Use `Space f` to format or enable `formatting.on_save` to run it before writes.

To try a local build you trust, run these commands from the repository root.

```shell
python3 scripts/build_grammar.py json
red plugin install --path packs/json --trust-native-grammars
red packs/json/example/settings.jsonc
```

## Grammar provenance

- Upstream: <https://github.com/tree-sitter/tree-sitter-json>
- Immutable grammar revision: `001c28d7a29832b06b0e831ec77845553c89b56d`
- Grammar license: `MIT`
- Source: pinned Arborium grammar and highlighting queries

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for complete attributions.
