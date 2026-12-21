# SQL for Red

SQL syntax highlighting, query navigation, and SQL language server integration.

## Install

The grammar runs native code in Red. If you trust the release, install and approve it in one step.

```shell
red plugin install --catalog sql-language --trust-native-grammars
```

On Red builds with language tools, `red language tools sql` shows setup options from [red-tools.toml](red-tools.toml). Older builds can use tools on `PATH`.

Syntax highlighting works without the optional `sqls` language server.

The optional [SQLFluff](https://docs.sqlfluff.com/en/stable/reference/cli.html) formatter is launched through `sqlfluff` and receives the document on standard input. Install SQLFluff and ensure `sqlfluff` is available on `PATH`. Use `Space f` to format or enable `formatting.on_save` to run it before writes.

To try a local build you trust, run these commands from the repository root.

```shell
python3 scripts/build_grammar.py sql
red plugin install --path packs/sql --trust-native-grammars
red packs/sql/example/query.sql
```

## Grammar provenance

- Upstream: <https://github.com/DerekStride/tree-sitter-sql>
- Immutable grammar revision: `fe77f6868d6cdea593052a6af390116495093dc1`
- Grammar license: `MIT`
- Source: pinned Arborium grammar and highlighting queries

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for complete attributions.
