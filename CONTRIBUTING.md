# Contributing a language pack

Each directory under `packs/` is an independently versioned Red language
package. A catalog entry means Red's maintainers have reviewed the package's
metadata, license, grammar provenance, pinned upstream revision, and release
build. It does not grant runtime trust to native grammar code; every user keeps
that approval boundary locally.

## Try the Elm example

Use a fresh checkout, Python 3.13, Node.js, a C compiler, and Tree-sitter CLI 0.25.10. Check `tree-sitter --version`. If needed, install that version with `cargo install tree-sitter-cli --version 0.25.10 --locked` or point `TREE_SITTER` at a matching executable.

[The Elm example](examples/elm.toml) lives outside the release inventory. Its overlay tells Red which files to match and gives the builder a small module with expected highlights. Review [the pinned grammar and its license](https://github.com/elm-tooling/tree-sitter-elm/tree/d0bec479c0422ed5eb01467790bd3912142fe987) before building. The builder loads the compiled library to check its exported symbol.

```shell
cp -n examples/elm.toml arborium/languages/elm.toml
python3 scripts/arborium.py sync elm
PYTHONPATH=scripts python3 scripts/validate_pack.py packs/elm
PYTHONPATH=scripts python3 scripts/build_grammar.py elm
python3 scripts/arborium.py sync elm --check
```

Inspect `packs/elm/red-plugin.toml` and the sample in `packs/elm/example/Greeting.elm`. The builder checks that the query captures `greet` as a function and `Hello, ` as string content. Put any extra highlighting rules in `packs/elm/queries/highlights.scm`. Sync preserves that file and regenerates the base query, manifest and sample from their sources.

If you trust the native build, run `red plugin install --path packs/elm --trust-native-grammars`, then `red packs/elm/example/Greeting.elm`. The installation points to this directory. Check that `:syntax` shows the Elm highlighter. To undo the test, run `red language untrust elm` and `red plugin remove elm-language` before deleting the checkout.

## Adapt the example

Check `arborium/inventory.json` for the language ID, eligibility and source revision. For an eligible language, create `arborium/languages/<id>.toml` from the example. Replace both IDs, file selectors, parser symbol, comment syntax, copyright notices, sample and capture expectations. Keep `validation.source` so sync creates the pack directory. See [HTML](arborium/languages/html.toml) for optional tools or [standalone sources](#standalone-sources-and-companion-grammars) for a grammar missing from the inventory.

Before contributing a new pack, add it to the README and the expected inventory in `scripts/tests/test_arborium.py`. Record which tools, host API and indentation rules it supports there and in `scripts/tests/test_indentation.py`. A local example can pass its build while these repository-wide tests still expect the previous set of packs.

## Required files

A pack must contain:

- `red-plugin.toml` with one or more language definitions and no Husk entrypoint,
  native companion, activation hook, or keymap;
- `catalog.toml` with its review tier and external tool requirements;
- a reviewed source-only metadata overlay in `arborium/languages/<pack>.toml`;
- the shared `scripts/build_grammar.py` builder, with an optional POSIX wrapper;
- `README.md`, `LICENSE`, and `THIRD_PARTY_NOTICES.md`;
- grammar queries and a representative example project.

Run the source checks and build before opening a pull request:

```shell
python3 scripts/arborium.py inventory --check
python3 scripts/arborium.py sync --check
PYTHONPATH=scripts python3 -m unittest discover -s scripts/tests
python3.13 scripts/validate_pack.py packs/<pack>
python3.13 scripts/build_grammar.py <pack>
python3.13 scripts/validate_pack.py packs/<pack>
```

Validation matrices and release tags discover reviewed pack slugs directly from
`arborium/languages/`; adding a reviewed metadata file automatically includes its
independent grammar in every supported target build.

An Arborium definition with no quality tier remains blocked by default. A
reviewed overlay may opt into the narrow exception only when it includes an
exact, digest-pinned source override for the same repository and commit plus a
`[review]` rationale. This records Red's independent source review without
changing Arborium's upstream inventory or allowing low-rated grammars through.

## Review checklist

- The package ID and language IDs are stable and do not collide with an existing
  pack.
- Upstream grammar source and commit are explicit, immutable, and reflected in
  `THIRD_PARTY_NOTICES.md`.
- Arborium's archive and every source override have an exact SHA-256 digest;
  source overrides explain why the reviewed upstream source differs. Local source
  patches declare package-relative paths and SHA-256 digests, are applied only
  after source verification, and use LF line endings through `.gitattributes`.
- Sources outside Arborium explicitly use `source.kind = "standalone"` and
  receive a separate review of their repository, commit, digest, license, and
  grammar coverage. Do not invent an Arborium quality tier for these sources.
- Arborium's numeric quality tier is not confused with Red's `official` or
  `curated` package tier.
- Highlight queries have compatible licensing and useful coverage.
- Generated base queries preserve Red-owned overlays and required capture
  scopes; inherited queries are not duplicated.
- Builds use Tree-sitter CLI 0.25.10, generate ABI 15, verify the grammar's
  exported symbol, and include any required external scanner.
- Optional injected languages never silently install or approve another native
  grammar.
- Language-server commands, formatter commands, root markers, and optional
  requirements work on representative projects. Formatters must read the
  document from stdin and emit only the formatted document on stdout.
- Generated grammar binaries and build outputs are not committed.

## Standalone sources and companion grammars

Use a standalone source only when the pinned Arborium inventory does not supply
the grammar needed by the pack. Keep the metadata in
`arborium/languages/<pack>.toml` so discovery, validation, builds, and releases
continue to use the shared tooling. The `[source]` table must include:

```toml
[source]
kind = "standalone"
repository = "https://github.com/owner/tree-sitter-example"
revision = "<full lowercase 40-character Git commit>"
archive_sha256 = "<SHA-256 of the pinned GitHub source archive>"
reason = "Why this independently reviewed source is needed"
license = "MIT"
has_scanner = false
```

Supply representative sample source and upstream copyright notices alongside
the existing package and language metadata. `language.highlight_overlay` is
the complete reviewed runtime query for a standalone grammar. Synchronization
retains the original query as `queries/upstream-<language-id>-highlights.scm`
for provenance; the manifest does not load it. Declare a reviewed
`language.injections` query when the grammar needs embedded-language support.

Add `[[companions]]` entries for additional grammars shipped by the same pack.
Each companion has its own `[companions.language]`, `[companions.source]`,
`[companions.validation]`, and `[companions.provenance]` tables. It must satisfy
the same source review and validation requirements as the primary grammar.
An injection-only companion can omit filename and extension selectors. The
builder produces each grammar separately, and the manifest declares both
artifacts so installation and digest-bound trust cover them.

The `tmux` pack is the reference: the primary grammar recognizes only
`.tmux.conf`, `tmux.conf`, `.tmux.conf.local`, and `tmux.conf.local`; its `tmuxf`
companion handles embedded formats. Neither grammar declares an LSP or
formatter. Tool metadata is optional: omit the table and its catalog requirement
when the pack does not provide that capability.

For this pack, run:

```shell
python3 scripts/arborium.py sync tmux
PYTHONPATH=scripts python3 -m unittest discover -s scripts/tests
python3 scripts/build_grammar.py tmux
python3 scripts/validate_pack.py packs/tmux
python3 scripts/arborium.py sync tmux --check
```

Verify representative configuration files in Red after installing the local
pack, including filename detection, nested formats, edits and undo, comments,
and opening an unrelated `.conf` file. Record the runtime result separately from
source validation and grammar-query checks.

## Optional tool installation

The plugin manifest defines what Red starts. The separate `red-tools.toml`
defines how a user can obtain the tool. Both belong to the same package
version. Keep install metadata out of `red-plugin.toml` and the v1 catalog so
older Red versions can still install the pack.

1. Add `install = "NAME"` under each `[lsp]` or `[formatter]` in the language
   overlay. Choose an entry in [arborium/tools.toml](arborium/tools.toml)
   that provides the configured executable. Syntax-only packs omit both roles.
2. For npm, pin a stable version and the package tarball's SHA-512 integrity
   from the npm registry. Confirm the package's exported commands. Include a
   separate pin for each Prettier `--plugin=NAME` argument. Review the runtime
   and peer dependencies. Test without lifecycle scripts in a clean project.
   The top-level `version` is the recommended pin. To offer an additional
   tested version of that tool, add its `version` and `integrity` in the
   pin's optional `releases` array. Test every version with the same plugins.
   A newer registry version alone does not authorize a download.
   Run `python3 scripts/check_tool_pins.py` to verify the published tarballs,
   package identities and exported commands. This check needs registry access
   and npm. It does not install or execute the downloaded tools.
3. Use a manual entry for a tool that depends on a system SDK or lacks a
   tested installer. Include setup instructions, any required component and
   an upstream repository when its release tags identify the tool. For
   example, the two PowerShell roles use different modules.
4. Bump the version of each affected package and run `python3 scripts/arborium.py sync`.
   Check all affected packs if you change a shared pin. Run source validation
   and the tests under Required files above. In an isolated profile, check
   `red language tools <id>`, try selecting an existing executable and test
   any offered installation. Verify an LSP response or actual formatted output.

Keep instructions as display text. The editor must never run a shell command
from this metadata. Changing the download source or version requires a new
pack release. The archive includes `red-tools.toml` alongside the manifest
and queries.

### Alternative servers and prerequisites

Use schema v1 for a single server and formatter. To offer a choice, add
`default_profile = "standard"` to the overlay's existing `[language]` table.
Declare named profiles and tools at the top level of that same overlay.
The generator then writes schema v2 in `red-tools.toml`. The manifest and
catalog retain their existing format and default commands.

This example shows the structure for a pack that already declares an LSP.
Replace the example commands and pin names with reviewed entries from
`arborium/tools.toml`.

```toml
[profiles.standard]
primary = "server"

[profiles.alternative]
primary = "second"
companions = ["lint"]

[tools.second]
command = "second-server"
args = ["--stdio"]
install = "second-server"
requires = ["sdk"]

[tools.lint]
command = "lint-server"
install = "lint-server"
requires = ["sdk"]

[tools.sdk]
command = "sample-sdk"
install = "sample-sdk"
```

- The default primary inherits the overlay's `[lsp]` command, arguments
  and installation pin. To add dependencies, put `requires` or `optional`
  under `[tools.server]`. Leave its command and pin in `[lsp]`.
- Omit `formatter` to manage formatting independently. If the default
  profile specifies a formatter ID, it inherits `[formatter]` in the same
  way. Another profile can reuse that ID or select a different tool.
- `requires` names prerequisites. `optional` names extra tools.
  `companions` names optional servers in priority order. Red includes
  transitive requirements and shares each tool ID within the selected group.
- For a rustup dependency, use `method = "rustup-component"`,
  `component = "rust-src"` or `"rust-analyzer"`, and
  `scope = "project-toolchain"`. Other entries use reviewed npm or manual pins.
- The generator rejects unknown IDs, cycles, conflicting commands and unused
  declarations. `off` and `custom` are reserved profile names.

Run the sync, validation and isolated checks above. Try each profile in two
projects, including with optional servers disabled. Confirm that older Red
versions still launch the manifest's default server and formatter.

## Releasing one pack

Set that pack's manifest version, merge the change, and push exactly one tag in
the form `<pack>/v<manifest-version>`. The serialized release workflow builds
target-specific archives, publishes an immutable GitHub release, merges the
new entry into the stable `catalog-v1` asset, and leaves other active packs at
their current versions.

The main branch validation summary lists manifest versions without a release
tag. After pushing a tag, verify the release and check `red plugin catalog`.

If the published catalog cannot be downloaded, the catalog job stops. Restore
access and rerun the failed job. Never substitute the empty repository catalog.

The workflow starts from the previously published catalog. Removing an overlay
stops future builds but leaves its entry in that catalog. The merge script
excludes `python-language` because Red bundles Python. Keep earlier release
assets available for users of older Red versions.

## Indentation rules

Packs that provide indentation rules declare `language.indent_queries` in their
Arborium metadata and ship the corresponding Red-owned query files plus
`tests/indent.json`.
The importer preserves these files and emits `grammar.indents` in the manifest.
They require Red host API `^0.12.0`; release the compatible editor before
publishing these pack versions.

The tmux pack omits indentation queries and fixtures and keeps its host API
requirement at `^0.10.0`. Syntax-only packs can omit indentation metadata.

The grammar builder compiles the queries against the pinned native grammar.
After building, run the fixtures through the actual matching Red binary:

```shell
python3 scripts/check_indents.py packs/c --red /path/to/red
python3 scripts/check_indents.py --all --red /path/to/red
```

The runner uses disposable configuration and grammar-trust stores. It does not
change the developer's installed packs or trust decisions. Cover an opening
line, a closing delimiter, and relevant language-specific edge cases.
See Red's `docs/LANGUAGES.md` for the versioned query and fixture contract.
