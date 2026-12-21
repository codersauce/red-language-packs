# Svelte for Red

Svelte syntax highlighting, embedded JavaScript and CSS, and Svelte language server integration.

## Install

The grammar runs native code in Red. If you trust the release, install and approve it in one step.

```shell
red plugin install --catalog svelte-language --trust-native-grammars
```

On Red builds with language tools, `red language tools svelte` shows setup options from [red-tools.toml](red-tools.toml). Older builds can use tools on `PATH`.

Syntax highlighting works without the optional `svelteserver` language server.

The optional [Prettier Svelte](https://github.com/sveltejs/prettier-plugin-svelte) formatter is launched through `prettier` and receives the document on standard input. Install Prettier and `prettier-plugin-svelte` in the project or globally. Use `Space f` to format or enable `formatting.on_save` to run it before writes.

To try a local build you trust, run these commands from the repository root.

```shell
python3 scripts/build_grammar.py svelte
red plugin install --path packs/svelte --trust-native-grammars
red packs/svelte/example/App.svelte
```

## Embedded languages

This grammar can highlight `css`, `javascript`, `scss`, `typescript` when those languages are available in Red. Installing this pack never implicitly installs or approves another native grammar.

## Grammar provenance

- Upstream: <https://github.com/tree-sitter-grammars/tree-sitter-svelte>
- Immutable grammar revision: `ae5199db47757f785e43a14b332118a5474de1a2`
- Grammar license: `MIT`
- Source: pinned Arborium grammar and highlighting queries

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for complete attributions.
