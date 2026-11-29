-- PDF-only display compatibility: normalize the decorative Kali shell prompt
-- separator in terminal transcripts. Do not modify the authored Markdown or commands.
function CodeBlock(block)
  block.text = block.text:gsub("root㉿kali", "root@kali"):gsub("kali㉿kali", "kali@kali")
  return block
end
