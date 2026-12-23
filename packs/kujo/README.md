# Kujo for Red

Kujo syntax highlighting, line comments and four-space indentation.

Recognizes `.kujo` files.

## Install

Once published in the catalog, you can install and approve all native grammars in this package together. Use this option only for a build you trust.

```shell
red plugin install --catalog kujo-language --trust-native-grammars
```

Native grammar approval is tied to each installed grammar's exact digest. No language server or formatter is required.

For local development, with Tree-sitter CLI 0.25.10 on PATH or in `TREE_SITTER`:

```shell
python3 scripts/build_grammar.py kujo
red plugin install --path packs/kujo --trust-native-grammars
red packs/kujo/example/greeting.kujo
```

## Grammar provenance

- `kujo`: <https://github.com/kujolang/tree-sitter-kujo>, revision `e06f0d6defaa111d90d342020efe2837cc6e3da3`, license `MIT`

The sources are pinned and SHA-256 verified independently of Arborium. The source checkout retains original queries in `queries/upstream-*-highlights.scm` for review; the manifest loads only the separately reviewed Red query files.

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for complete attributions.

## Try the example

Open `example/greeting.kujo` and check `:syntax` for the Kujo highlighter.
With Red's default theme, the function name `greet` is blue at both the
definition and the call, the parameter `name` is italic, and `true` and
`2` are gold. Open a line inside the loop to try automatic indentation.
Use `//` for line comments.

Editing does not require the Kujo runtime. If you have Kujo installed,
run `kujo run packs/kujo/example/greeting.kujo` from the repository root
to print two greetings.
