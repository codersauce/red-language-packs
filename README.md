# Red language packs

Official language packs for the [Red editor](https://github.com/codersauce/red).

This repository is the shared authoring and release home. Every directory under
`packs/` remains an independent Red package with its own manifest, version, release,
installation state, and native-grammar approval boundary.

## Add a language

For a first pack, start with [the Elm example](examples/elm.toml). It adds syntax highlighting and line comments without a language server. Follow the [local walkthrough](CONTRIBUTING.md#try-the-elm-example) to build and test it.

To work with Codex, open this checkout and try the [add-red-language skill](.agents/skills/add-red-language/SKILL.md) with this prompt.

> Use $add-red-language to add syntax highlighting for .elm files. Start with the Elm example, verify the captures, and leave installation to me.

## Packs

- [`packs/blood`](packs/blood) — Blood highlighting, indentation and `blood lsp` integration.
- `packs/c` — C highlighting and clangd integration.
- `packs/c-sharp` — C# highlighting and C# language server integration.
- `packs/cpp` — C++ highlighting, inherited C queries, and clangd integration.
- `packs/css` — CSS highlighting and CSS language server integration.
- `packs/dockerfile` — Dockerfile and Containerfile highlighting with Docker language server integration.
- `packs/go` — Go highlighting and gopls integration.
- `packs/html` — HTML highlighting with embedded CSS and JavaScript, plus HTML language server integration.
- `packs/java` — Java highlighting and JDTLS integration.
- `packs/json` — JSON and JSONC highlighting and JSON language server integration.
- `packs/kotlin` — Kotlin highlighting and Kotlin language server integration.
- [`packs/kujo`](packs/kujo) — Kujo highlighting, line comments and four-space indentation.
- `packs/php` — PHP highlighting and Intelephense integration.
- `packs/powershell` — PowerShell highlighting and PowerShell Editor Services integration.
- `packs/sql` — SQL highlighting and SQL language server integration.
- `packs/svelte` — Svelte highlighting with embedded scripts and styles, plus Svelte language server integration.
- `packs/swift` — Swift highlighting and SourceKit-LSP integration.
- `packs/tmux` — tmux configuration and embedded format-string highlighting.
- `packs/vue` — Vue single-file component highlighting and Vue language server integration.
- `packs/zig` — Zig highlighting, ZLS integration, and `zig fmt` formatting.

Browse the published catalog with `red plugin catalog`, or install a pack by
its stable ID:

```shell
red plugin install --catalog go-language
red plugin install --catalog html-language
red plugin install --catalog powershell-language
red plugin install --catalog swift-language
red plugin install --catalog zig-language
```

Grammars run native code inside Red. Builds with interactive approval trust
the exact grammar bytes during an interactive install. Use
`--no-trust-native-grammars` on those builds to inspect a pack first. On
Red 0.16.3 or in scripts, use `--trust-native-grammars` to approve a build
you trust during installation.

Red now bundles Python. If your editor still needs the standalone pack,
download the [Python v0.3.0 bundle](https://github.com/codersauce/red-language-packs/releases/tag/python/v0.3.0)
for your platform, extract it, and run `red plugin install --path <directory>`
with the directory containing `red-plugin.toml`.

## Development

Arborium is a pinned, digest-verified build-time grammar and query source. It
is never installed as one aggregate runtime package. Red-owned metadata under
`arborium/languages/` controls each pack's identity, selectors, comments,
language-server command, reviewed query overlays, and any justified upstream
source override.

A grammar absent from the pinned Arborium inventory can use an explicit
`source.kind = "standalone"` overlay. Standalone sources must pin their own
repository, commit, archive digest, license, and review reason. They have no
Arborium quality tier. A pack can include companion grammars when its embedded
language needs a separate parser; every companion has its own reviewed source
and native grammar artifact.

Inspect the complete upstream inventory and regenerate the reviewed packs:

```shell
python3 scripts/arborium.py inventory
python3 scripts/arborium.py sync
python3 scripts/arborium.py list
python3 scripts/validate_pack.py --all
```

Only languages with an explicit Red metadata overlay are generated. The importer
rejects unpinned upstream sources, licenses outside the allowlist, immature
quality tiers, missing reviewed metadata, and regressions in required highlight
captures. It also records optional injected-language dependencies and unsupported
injection-query features without implicitly installing another grammar. Adding a
reviewed metadata overlay scaffolds its manifest, catalog metadata, provenance,
example, query overlay, and documentation without changing another pack.

Build a pack's pinned ABI-15 grammar with Tree-sitter CLI 0.25.10, then install
that checkout with Red:

```shell
python3 scripts/build_grammar.py go
red plugin install --path packs/go --trust-native-grammars
```

Use `scripts/validate_pack.py packs/go` to validate source metadata and
`scripts/package_release.py` to assemble the deterministic, target-specific bundle
consumed by Red's curated catalog. See [CONTRIBUTING.md](CONTRIBUTING.md) for
the pack contract and review checklist.

## Optional servers and formatters

On builds with language tools, `red language tools html` shows the installed
server and formatter and their setup options. To select or install a tool,
open **Tools** for the package in `:plugins`. Grammar approval never authorizes
installing external software.

Each pack with tools includes a generated `red-tools.toml`. The table shows
which roles have pinned npm versions. These require Node.js and npm. The
remaining roles include setup instructions for the project's toolchain,
including any additional modules and subcommands.

| Packs | Language server | Formatter |
|---|---|---|
| CSS, HTML, JSON, PHP, Svelte, Vue | npm | npm |
| Dockerfile | npm | Manual |
| C, C++, C#, Go, Java, Kotlin, PowerShell, SQL, Swift, Zig | Manual | Manual |
| Blood | Manual (`blood lsp`) | None |
| Kujo | None | None |
| tmux, including tmuxf | None | None |

Red 0.16.3 ignores this file and can still use the tools on your `PATH`.
See the [authoring guide](CONTRIBUTING.md#optional-tool-installation).

### tmux

The tmux pack contains two grammars: `tmux` for configuration commands and
`tmuxf` for embedded format strings. It recognizes the exact basenames
`.tmux.conf`, `tmux.conf`, `.tmux.conf.local`, and `tmux.conf.local`, including
`~/.config/tmux/tmux.conf`. Other `.conf` files keep their existing detection.
The pack provides syntax highlighting and `#` comments without a language server
or formatter.

Build and install both grammars from this checkout:

```shell
python3 scripts/arborium.py sync tmux
python3 scripts/build_grammar.py tmux
python3 scripts/validate_pack.py packs/tmux
red plugin install --path packs/tmux --trust-native-grammars
red packs/tmux/example/.tmux.conf
```

The source lock pins the MIT-licensed `Freed-Wu/tree-sitter-tmux` and
`Freed-Wu/tree-sitter-tmuxf` repositories independently. Runtime highlighting
uses reviewed Red queries; the original upstream highlight queries remain in
the package for provenance. See [the tmux pack](packs/tmux/README.md) for the
source revisions and supported syntax.

## Indentation

Packs with Red indentation queries include portable regression fixtures.
See [CONTRIBUTING.md](CONTRIBUTING.md#indentation-rules) for the query workflow
and end-to-end checks. These pack versions require Red host API 0.12.0.
The tmux pack has no indentation queries and remains compatible with host API
0.10.0.

## Releases

Packs are released independently with tags such as `go/v0.1.0` and
`swift/v0.1.0`. The release workflow publishes one package bundle per runner target
and refreshes the `catalog-v1` release asset used by Red.
