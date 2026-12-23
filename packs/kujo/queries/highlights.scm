; Adapted from kujolang/tree-sitter-kujo under MIT. See THIRD_PARTY_NOTICES.md.

"func" @keyword
"let" @keyword
"const" @keyword
"mut" @keyword
"if" @keyword
"else" @keyword
"for" @keyword
"in" @keyword
"while" @keyword
"return" @keyword
"async" @keyword
"await" @keyword
"struct" @keyword
"match" @keyword
"case" @keyword
"default" @keyword
"import" @keyword
"from" @keyword
"export" @keyword
"enum" @keyword
"loop" @keyword
"try" @keyword
"except" @keyword
(break_statement) @keyword
(continue_statement) @keyword

; A catch-all identifier capture would override function and parameter styles.
(function_definition
  name: (identifier) @function)

(call_expression
  function: (identifier) @function.call)

(field_access field: (identifier) @property)
(optional_field_access field: (identifier) @property)
(call_expression
  function: (field_access field: (identifier) @function.method.call))

(struct_field name: (identifier) @property)
(field_initializer name: (identifier) @property)
(struct_definition name: (identifier) @type)
(struct_literal name: (identifier) @type)
(enum_definition name: (identifier) @type)
(enum_definition variant: (identifier) @constant.builtin)
(enum_variant type: (identifier) @type)
(enum_variant variant: (identifier) @constant.builtin)
(type_annotation (identifier) @type)

(variable_declaration
  name: (identifier) @variable)

(parameter_list
  (identifier) @variable.parameter)

(number) @constant.builtin.number
(boolean) @constant.builtin.boolean
(null) @constant.builtin
(string) @string
(comment) @comment
