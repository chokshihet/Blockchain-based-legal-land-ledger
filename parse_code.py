import re

# Read the extracted code
with open('extracted_code.txt', 'r', encoding='utf-8') as f:
    content = f.read()

# Remove excessive newlines and reformat
# Join lines that are clearly part of the same statement
lines = content.split('\n')
formatted_lines = []
i = 0
while i < len(lines):
    line = lines[i].strip()
    if not line:
        formatted_lines.append('')
        i += 1
        continue
    
    # Check if this is a single token that should be joined with next
    if i < len(lines) - 1:
        next_line = lines[i + 1].strip()
        # Join if current is a keyword/token and next is also a token
        if (line and next_line and 
            not line.endswith((';', '}', '{', '(', ')', '[', ']', ',', ':')) and
            not next_line.startswith(('//', '/*', '*', 'import', 'export', 'const', 'let', 'var', 'function', 'return', 'if', 'else', 'for', 'while'))):
            formatted_lines.append(line + ' ' + next_line)
            i += 2
            continue
    
    formatted_lines.append(line)
    i += 1

# Write formatted code
with open('formatted_code.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(formatted_lines))

print("Code formatted and saved to formatted_code.txt")
