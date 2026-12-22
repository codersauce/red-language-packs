# C for Red

C syntax highlighting, project detection, and clangd integration.

## Install

The grammar runs native code in Red. If you trust the release, install and approve it in one step.

```shell
red plugin install --catalog c-language --trust-native-grammars
```

On Red builds with language tools, `red language tools c` shows setup options from [red-tools.toml](red-tools.toml). Older builds can use tools on `PATH`.

Syntax highlighting works without the optional `clangd` language server.

The optional [clang-format](https://clang.llvm.org/docs/ClangFormat.html) formatter is launched through `clang-format` and receives the document on standard input. Install clang-format and ensure `clang-format` is available on `PATH`. Use `Space f` to format or enable `formatting.on_save` to run it before writes.

To try a local build you trust, run these commands from the repository root.

```shell
python3 scripts/build_grammar.py c
red plugin install --path packs/c --trust-native-grammars
red packs/c/example/main.c
```

## Grammar provenance

- Upstream: <https://github.com/tree-sitter/tree-sitter-c>
- Immutable grammar revision: `ae19b676b13bdcc13b7665397e6d9b14975473dd`
- Grammar license: `MIT`
- Source: pinned Arborium grammar and highlighting queries

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for complete attributions.
