# Swift for Red

The official Swift language pack for the [Red editor](https://github.com/codersauce/red).

It provides Tree-sitter syntax highlighting, SwiftPM workspace detection,
four-space indentation, `//` comments, and SourceKit-LSP support for hover,
completion, go-to-definition, diagnostics, symbols, and inlay hints.

## Requirements

- Red with external language-package support
- Xcode or another Swift toolchain for optional `sourcekit-lsp` and `swift format`
- Git, a C compiler and the [Tree-sitter CLI](https://github.com/tree-sitter/tree-sitter)
  only if you plan to build the grammar from source

Install the pinned Tree-sitter CLI with:

```shell
cargo install tree-sitter-cli --version 0.25.10 --locked
```

Red launches `swift format` with the document on standard input when you press
`Space f`. Enable `formatting.on_save` to format immediately before writes.

## Install

The grammar runs native code in Red. If you trust this release, install
and approve it in one step.

```shell
red plugin install --catalog swift-language --trust-native-grammars
```

On Red builds with language tools, `red language tools swift` shows setup
options from [red-tools.toml](red-tools.toml). Older builds use tools on `PATH`.

For pack development, build the pinned Swift grammar and install this checkout
as a custom local package:

```shell
git clone https://github.com/codersauce/red-language-packs.git
cd red-language-packs
sh packs/swift/build-grammar.sh
red plugin install --path packs/swift --trust-native-grammars
```

The flag approves this exact parser. Review and approve a new build after
replacing it.

If Red is already running, apply the updated language definitions with:

```vim
:languages reload
```

## Try the example

Open the included SwiftPM executable:

```shell
red example/Sources/RedSwiftExample/main.swift
```

Place the cursor on `FriendlyGreeter` and press `K` to open SourceKit hover
documentation, or press `g d` to jump to its definition. The example also
exercises documentation comments, generics, protocols, async functions,
interpolated strings, diagnostics, and inlay hints.

Run it independently with:

```shell
swift run --package-path example
```

Any existing `.swift` file works as well. SourceKit-LSP uses the closest
`Package.swift` or `.git` directory as its workspace root.

## Grammar provenance

The build uses `alex-pinkus/tree-sitter-swift`, pinned to commit
`8abb3e8b33256d89127a35e87480736f74755ff9`. This reviewed source override
retains the upstream Swift external-scanner allocation fix rather than adopting
Arborium's older scanner. Highlight and optional injection queries come from
Arborium v2.18.1, with Red-owned refinements layered on top; see
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
