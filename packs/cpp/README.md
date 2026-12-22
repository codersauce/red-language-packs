# C++ for Red

C++ syntax highlighting, inherited C queries, and clangd integration.

## Install

The grammar runs native code in Red. If you trust the release, install and approve it in one step.

```shell
red plugin install --catalog cpp-language --trust-native-grammars
```

On Red builds with language tools, `red language tools cpp` shows setup options from [red-tools.toml](red-tools.toml). Older builds can use tools on `PATH`.

Syntax highlighting works without the optional `clangd` language server.

The optional [clang-format](https://clang.llvm.org/docs/ClangFormat.html) formatter is launched through `clang-format` and receives the document on standard input. Install clang-format and ensure `clang-format` is available on `PATH`. Use `Space f` to format or enable `formatting.on_save` to run it before writes.

To try a local build you trust, run these commands from the repository root.

```shell
python3 scripts/build_grammar.py cpp
red plugin install --path packs/cpp --trust-native-grammars
red packs/cpp/example/main.cpp
```

## Grammar provenance

- Upstream: <https://github.com/tree-sitter/tree-sitter-cpp>
- Immutable grammar revision: `12bd6f7e96080d2e70ec51d4068f2f66120dde35`
- Grammar license: `MIT`
- Source: pinned Arborium grammar and highlighting queries

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for complete attributions.
