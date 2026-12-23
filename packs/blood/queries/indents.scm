["{" "(" "["] @indent.begin
["}" ")" "]"] @indent.end
[
  (line_comment) (doc_comment) (shebang)
  (string) (raw_string) (block_string) (bytes_string) (c_string) (char)
] @indent.ignore
