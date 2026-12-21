# Vue for Red

Vue single-file component highlighting, embedded JavaScript and CSS, and Vue language server integration.

## Install

The grammar runs native code in Red. If you trust the release, install and approve it in one step.

```shell
red plugin install --catalog vue-language --trust-native-grammars
```

On Red builds with language tools, `red language tools vue` shows setup options from [red-tools.toml](red-tools.toml). Older builds can use tools on `PATH`.

Syntax highlighting works without the optional `vue-language-server` language server.

The optional [Prettier](https://prettier.io/docs/cli/) formatter is launched through `prettier` and receives the document on standard input. Install Prettier locally or globally so `prettier` is available. Use `Space f` to format or enable `formatting.on_save` to run it before writes.

To try a local build you trust, run these commands from the repository root.

```shell
python3 scripts/build_grammar.py vue
red plugin install --path packs/vue --trust-native-grammars
red packs/vue/example/App.vue
```

## Embedded languages

This grammar can highlight `css`, `javascript`, `scss`, `typescript` when those languages are available in Red. Installing this pack never implicitly installs or approves another native grammar.

## Grammar provenance

- Upstream: <https://github.com/tree-sitter-grammars/tree-sitter-vue>
- Immutable grammar revision: `22bdfa6c9fc0f5ffa44c6e938ec46869ac8a99ff`
- Grammar license: `MIT`
- Source: pinned Arborium grammar and highlighting queries

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for complete attributions.
