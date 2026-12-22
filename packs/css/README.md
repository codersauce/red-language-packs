# CSS for Red

CSS syntax highlighting, selector support, and CSS language server integration.

## Install

The grammar runs native code in Red. If you trust the release, install and approve it in one step.

```shell
red plugin install --catalog css-language --trust-native-grammars
```

On Red builds with language tools, `red language tools css` shows setup options from [red-tools.toml](red-tools.toml). Older builds can use tools on `PATH`.

Syntax highlighting works without the optional `vscode-css-language-server` language server.

The optional [Prettier](https://prettier.io/docs/cli/) formatter is launched through `prettier` and receives the document on standard input. Install Prettier locally or globally so `prettier` is available. Use `Space f` to format or enable `formatting.on_save` to run it before writes.

To try a local build you trust, run these commands from the repository root.

```shell
python3 scripts/build_grammar.py css
red plugin install --path packs/css --trust-native-grammars
red packs/css/example/styles.css
```

## Grammar provenance

- Upstream: <https://github.com/tree-sitter/tree-sitter-css>
- Immutable grammar revision: `dda5cfc5722c429eaba1c910ca32c2c0c5bb1a3f`
- Grammar license: `MIT`
- Source: pinned Arborium grammar and highlighting queries

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for complete attributions.
