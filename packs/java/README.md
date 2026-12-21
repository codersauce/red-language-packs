# Java for Red

Java syntax highlighting, Maven and Gradle project detection, and JDTLS integration.

## Install

The grammar runs native code in Red. If you trust the release, install and approve it in one step.

```shell
red plugin install --catalog java-language --trust-native-grammars
```

On Red builds with language tools, `red language tools java` shows setup options from [red-tools.toml](red-tools.toml). Older builds can use tools on `PATH`.

Syntax highlighting works without the optional `jdtls` language server.

The optional [google-java-format](https://github.com/google/google-java-format) formatter is launched through `google-java-format` and receives the document on standard input. Install google-java-format and ensure `google-java-format` is available on `PATH`. Use `Space f` to format or enable `formatting.on_save` to run it before writes.

To try a local build you trust, run these commands from the repository root.

```shell
python3 scripts/build_grammar.py java
red plugin install --path packs/java --trust-native-grammars
red packs/java/example/Greeter.java
```

## Grammar provenance

- Upstream: <https://github.com/tree-sitter/tree-sitter-java>
- Immutable grammar revision: `e10607b45ff745f5f876bfa3e94fbcc6b44bdc11`
- Grammar license: `MIT`
- Source: pinned Arborium grammar and highlighting queries

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for complete attributions.
