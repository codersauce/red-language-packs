# Blood for Red

Blood syntax highlighting, four-space indentation and optional language server support.

Recognizes `.blood` files.

## Install

Once published in the catalog, you can install and approve all native grammars in this package together. Use this option only for a build you trust.

```shell
red plugin install --catalog blood-language --trust-native-grammars
```

Native grammar approval is tied to each installed grammar's exact digest. Optional tools: `blood` (Hover, go-to-definition and diagnostics).

For local development, with Tree-sitter CLI 0.25.10 on PATH or in `TREE_SITTER`:

```shell
python3 scripts/build_grammar.py blood
red plugin install --path packs/blood --trust-native-grammars
red packs/blood/example/main.blood
```

## Grammar provenance

- `blood`: <https://github.com/anomalyco/tree-sitter-blood>, revision `53868306130cb4039580b2d12bf9d57684f93ab8`, license `MIT`

The sources are pinned and SHA-256 verified independently of Arborium. The source checkout retains original queries in `queries/upstream-*-highlights.scm` for review; the manifest loads only the separately reviewed Red query files.

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for complete attributions.

## Working with Blood

The pack recognizes source files and the `package.blood` and `workspace.blood`
manifests. Use `//` for line comments. Highlighting and indentation work
without the compiler.

For hover, go-to-definition and diagnostics, install the
[Blood toolchain](https://blood-lang.org/) and put `blood` on your PATH before
starting Red. Red launches `blood lsp` in the project. The pack does not
configure a separate formatter.

To try the example with Blood 0.0.19, run these commands from the repository root.

```shell
cd packs/blood/example
blood check
blood test
blood run
```

The program prints `Good morning, Red!`. Open `main.blood` and try jumping
from the call to `greeting_for(9)` to its definition.
