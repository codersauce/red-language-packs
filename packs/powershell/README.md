# PowerShell for Red

PowerShell syntax highlighting, module detection, and PowerShell Editor Services integration.

## Install

The grammar runs native code in Red. If you trust the release, install and approve it in one step.

```shell
red plugin install --catalog powershell-language --trust-native-grammars
```

On Red builds with language tools, `red language tools powershell` shows setup options from [red-tools.toml](red-tools.toml). Older builds can use tools on `PATH`.

The optional [PowerShell Editor Services](https://github.com/PowerShell/PowerShellEditorServices#usage) language server is launched through `pwsh`. Install its released module on PowerShell's module path before opening a project. Syntax highlighting works without it.

The optional [PSScriptAnalyzer](https://learn.microsoft.com/powershell/utility-modules/psscriptanalyzer/overview) formatter is launched through `pwsh` and receives the document on standard input. Install PSScriptAnalyzer for PowerShell so `Invoke-Formatter` is available to `pwsh`. Use `Space f` to format or enable `formatting.on_save` to run it before writes.

To try a local build you trust, run these commands from the repository root.

```shell
python3 scripts/build_grammar.py powershell
red plugin install --path packs/powershell --trust-native-grammars
red packs/powershell/example/Get-Greeting.ps1
```

## Grammar provenance

- Upstream: <https://github.com/airbus-cert/tree-sitter-powershell>
- Immutable grammar revision: `9379c77984af1f3d3d7e3cc5e897de3496725280`
- Grammar license: `MIT`
- Source: pinned Arborium grammar and highlighting queries

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for complete attributions.
