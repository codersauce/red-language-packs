---
name: add-red-language
description: Create or extend a Red editor language pack in codersauce/red-language-packs. Use for Tree-sitter highlighting, file associations, or optional language server and formatter support in a pack.
---

# Add a Red language pack

Work from the repository root. Read `CONTRIBUTING.md` and inspect the nearest overlay in `arborium/languages/`. Keep a request for syntax coloring usable without external tools.

## Choose the source

- Compare `red language detect --json FILE` on a representative file with `red plugin catalog` and `python3 scripts/arborium.py list`. A detected filetype can lack a highlighter. The catalog shows releases, while the script lists source packs. Extend an existing pack when appropriate. If only a new extension for an existing syntax is needed, consider a user-config association.
- Look up the grammar in `arborium/inventory.json`. Check its ID, eligibility, blockers, revision, license, scanner and query dependencies. For an eligible grammar use the source pinned in `arborium/source.toml`. Verify copyright and query provenance at the pinned revisions before building.
- For an absent grammar follow the standalone source checklist in `CONTRIBUTING.md` and inspect `arborium/languages/tmux.toml`. Pin the repository, full commit, archive SHA-256, license and reason. Supply the full reviewed runtime query. Never bypass a blocked inventory entry with a standalone source. For an unrated entry check the narrow review exception documented in the checklist.

## Author and generate

1. Start a new syntax-only Arborium overlay from `examples/elm.toml`. Put it in `arborium/languages/SLUG.toml`. Match the filename to the language ID, use a unique package ID such as `SLUG-language`, and choose the minimum supported Red host API for the features used. Check the parser symbol and use precise extensions without dots or exact filenames. Avoid conflicts with existing filetypes and aliases.
2. Supply actual upstream notices in `[provenance]`. Include both `validation.sample` and `validation.source` to generate a new pack directory. Use real capture names without `@`. The sync checks `minimum_capture_scopes` against query text. The build checks `required_captures` and optional token-level `capture_assertions` against the sample. Exercise the requested syntax and reject parse errors for a valid sample.
3. Run `python3 scripts/arborium.py sync SLUG`. Inspect the generated manifest, notices, catalog metadata, sample and queries. Put Red-specific refinements in the file named by `highlight_overlay`. Edit generated content through the source metadata. Keep existing hand-maintained files intact. Never commit grammar binaries.
4. For requested tools see `arborium/languages/html.toml`. Verify the executable, arguments, project markers and purpose. Select an `install` entry from `arborium/tools.toml` per role for the generated `red-tools.toml`. Follow the review and test steps under Optional tool installation in `CONTRIBUTING.md`. Formatters must read stdin and write only formatted source to stdout. For indentation, follow the API, query and fixture requirements in `CONTRIBUTING.md`.
5. For a new contribution, update the README pack list and the expected inventory and capabilities in `scripts/tests/test_arborium.py` and `scripts/tests/test_indentation.py`. Preserve checks for existing packs. Explicitly test omitted features for a syntax-only pack. Release discovery reads the overlays automatically.

## Verify

Use Python 3.13 as in CI. Replace SLUG with the pack directory name. Check the exact Tree-sitter CLI version in `arborium/source.toml` and set `TREE_SITTER` if it is outside PATH. Building generates and loads native code, so review the sources first.

```sh
python3 scripts/arborium.py inventory --check
python3 scripts/arborium.py sync --check
PYTHONPATH=scripts python3 -m unittest discover -s scripts/tests
PYTHONPATH=scripts python3 scripts/validate_pack.py packs/SLUG
PYTHONPATH=scripts python3 scripts/build_grammar.py SLUG
PYTHONPATH=scripts python3 scripts/validate_pack.py packs/SLUG
```

For indentation, also run `python3 scripts/check_indents.py packs/SLUG --red /path/to/red` with the built grammar. Report unavailable checks separately.

For an authorized runtime test, use the same disposable `XDG_CONFIG_HOME` throughout. Check `red plugin install --help`. When installing interactively without authorization to load native code, pass `--no-trust-native-grammars` if supported. Older builds defer approval by default. Leave approval of the exact native bytes to the user unless expressly authorized (`red language trust LANGUAGE_ID`). Keep normal installs and trust stores untouched. Verify detection and highlighting on the sample and check an unrelated filename. Inspect colors in Red and try comments, edits and undo. Test any server in a real project with hover and go-to-definition, and formatting with `Space f`. Distinguish source checks, capture tests and observed editor behavior. Leave publication to the separate release workflow.
