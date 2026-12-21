# Kotlin for Red

Kotlin syntax highlighting, Gradle project detection, and Kotlin language server integration.

## Install

The grammar runs native code in Red. If you trust the release, install and approve it in one step.

```shell
red plugin install --catalog kotlin-language --trust-native-grammars
```

On Red builds with language tools, `red language tools kotlin` shows setup options from [red-tools.toml](red-tools.toml). Older builds can use tools on `PATH`.

Syntax highlighting works without the optional `kotlin-language-server` language server.

The optional [ktlint](https://ktlint.github.io/ktlint/latest/install/cli/) formatter is launched through `ktlint` and receives the document on standard input. Install ktlint and ensure `ktlint` is available on `PATH`. Use `Space f` to format or enable `formatting.on_save` to run it before writes.

To try a local build you trust, run these commands from the repository root.

```shell
python3 scripts/build_grammar.py kotlin
red plugin install --path packs/kotlin --trust-native-grammars
red packs/kotlin/example/Main.kt
```

## Grammar provenance

- Upstream: <https://github.com/fwcd/tree-sitter-kotlin>
- Immutable grammar revision: `57fb4560ba8641865bc0baa6b3f413b236112c4c`
- Grammar license: `MIT`
- Source: pinned Arborium grammar and highlighting queries

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for complete attributions.
