# Dockerfile for Red

Dockerfile and Containerfile syntax highlighting and Docker language server integration.

## Install

The grammar runs native code in Red. If you trust the release, install and approve it in one step.

```shell
red plugin install --catalog dockerfile-language --trust-native-grammars
```

On Red builds with language tools, `red language tools dockerfile` shows setup options from [red-tools.toml](red-tools.toml). Older builds can use tools on `PATH`.

Syntax highlighting works without the optional `docker-langserver` language server.

The optional [dockerfmt](https://github.com/reteps/dockerfmt) formatter is launched through `dockerfmt` and receives the document on standard input. Install dockerfmt and ensure `dockerfmt` is available on `PATH`. Use `Space f` to format or enable `formatting.on_save` to run it before writes.

To try a local build you trust, run these commands from the repository root.

```shell
python3 scripts/build_grammar.py dockerfile
red plugin install --path packs/dockerfile --trust-native-grammars
red packs/dockerfile/example/Dockerfile
```

## Grammar provenance

- Upstream: <https://github.com/camdencheek/tree-sitter-dockerfile>
- Immutable grammar revision: `971acdd908568b4531b0ba28a445bf0bb720aba5`
- Grammar license: `MIT`
- Source: pinned Arborium grammar and highlighting queries

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for complete attributions.
