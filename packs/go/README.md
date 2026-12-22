# Go for Red

The official Go language pack for the [Red editor](https://github.com/codersauce/red).

It provides Tree-sitter syntax highlighting, Go module and workspace detection,
four-column indentation, line comments, and gopls support for hover,
completion, go-to-definition, diagnostics, symbols, formatting, and inlay hints.

## Requirements

- Red with external language-package support.
- A Go toolchain for `gofmt`, plus gopls for language-server features.
  Syntax highlighting works without either.
- Git, a C compiler and the [Tree-sitter CLI](https://github.com/tree-sitter/tree-sitter)
  only if you plan to build the grammar from source.

Install the pinned CLI for a source build.

~~~shell
cargo install tree-sitter-cli --version 0.25.10 --locked
~~~

Choose a [gopls version](https://go.dev/gopls/) compatible with your Go
version and add the installed gopls executable to your PATH.

Red launches `gofmt` with the document on standard input when you press
`Space f`. Enable `formatting.on_save` to format immediately before writes.

## Install

The grammar runs native code in Red. If you trust this release, install
and approve it in one step.

~~~shell
red plugin install --catalog go-language --trust-native-grammars
~~~

On Red builds with language tools, `red language tools go` shows setup
options from [red-tools.toml](red-tools.toml). Older builds use tools on `PATH`.

For pack development, build the pinned Go grammar and install this checkout as
a custom local package:

~~~shell
git clone https://github.com/codersauce/red-language-packs.git
cd red-language-packs
sh packs/go/build-grammar.sh
red plugin install --path packs/go --trust-native-grammars
~~~

The flag approves this exact parser. Review and approve a new build after
replacing it.

If Red is already running, reload its language definitions:

~~~vim
:languages reload
~~~

## Try the example

Open the included Go module:

~~~shell
red example/main.go
~~~

Place the cursor on FriendlyGreeter and press K for hover documentation, or
press g d to jump to its definition. The example also exercises interfaces,
generic functions, methods, struct fields, context cancellation, channels,
strings, and built-in functions.

Run it independently:

~~~shell
cd example
go run .
go test ./...
~~~

If Go is installed with mise but not enabled globally, activate the installed
version for one command:

~~~shell
mise exec go@1.26.3 -- go -C example run .
~~~

Any existing Go source file works as well. gopls selects the nearest go.work,
go.mod, or Git repository as its workspace root.

## Grammar provenance

The build imports [tree-sitter/tree-sitter-go](https://github.com/tree-sitter/tree-sitter-go)
through Arborium v2.18.1, pinned to grammar commit
`2346a3ab1bb3857b48b29d779a1ef9799a248cd7`. Red's reviewed query overlay
preserves richer function, parameter, import, punctuation, and builtin
highlighting on top of Arborium's MIT-licensed base query; see
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
