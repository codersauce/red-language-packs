# HTML for Red

HTML syntax highlighting, embedded CSS and JavaScript, and HTML language server integration.

## Install

The grammar runs native code in Red. If you trust the release, install and approve it in one step.

```shell
red plugin install --catalog html-language --trust-native-grammars
```

On Red builds with language tools, `red language tools html` shows setup options from [red-tools.toml](red-tools.toml). Older builds can use tools on `PATH`.

Syntax highlighting works without the optional `vscode-html-language-server` language server.

The optional [Prettier](https://prettier.io/docs/cli/) formatter is launched through `prettier` and receives the document on standard input. Install Prettier locally or globally so `prettier` is available. Use `Space f` to format or enable `formatting.on_save` to run it before writes.

To try a local build you trust, run these commands from the repository root.

```shell
python3 scripts/build_grammar.py html
red plugin install --path packs/html --trust-native-grammars
red packs/html/example/index.html
```

## Embedded languages

This grammar can highlight `css`, `javascript` when those languages are available in Red. Installing this pack never implicitly installs or approves another native grammar.

## Grammar provenance

- Upstream: <https://github.com/tree-sitter/tree-sitter-html>
- Immutable grammar revision: `73a3947324f6efddf9e17c0ea58d454843590cc0`
- Grammar license: `MIT`
- Source: pinned Arborium grammar and highlighting queries

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for complete attributions.
