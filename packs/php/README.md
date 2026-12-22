# PHP for Red

PHP syntax highlighting, Composer project detection, and Intelephense integration.

## Install

The grammar runs native code in Red. If you trust the release, install and approve it in one step.

```shell
red plugin install --catalog php-language --trust-native-grammars
```

On Red builds with language tools, `red language tools php` shows setup options from [red-tools.toml](red-tools.toml). Older builds can use tools on `PATH`.

Syntax highlighting works without the optional `intelephense` language server.

The optional [Prettier PHP](https://github.com/prettier/plugin-php) formatter is launched through `prettier` and receives the document on standard input. Install Prettier and `@prettier/plugin-php` in the project or globally. Use `Space f` to format or enable `formatting.on_save` to run it before writes.

To try a local build you trust, run these commands from the repository root.

```shell
python3 scripts/build_grammar.py php
red plugin install --path packs/php --trust-native-grammars
red packs/php/example/index.php
```

## Embedded languages

This grammar can highlight `phpdoc` when those languages are available in Red. Installing this pack never implicitly installs or approves another native grammar.

## Grammar provenance

- Upstream: <https://github.com/tree-sitter/tree-sitter-php>
- Immutable grammar revision: `7d07b41ce2d442ca9a90ed85d0075eccc17ae315`
- Grammar license: `MIT`
- Source: pinned Arborium grammar and highlighting queries

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for complete attributions.
