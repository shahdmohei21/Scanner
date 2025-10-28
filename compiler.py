import re

KEYWORDS = {
    "tipoff", "plan", "referee", "timeout", "drill", "practice",
    "score", "parrot", "ear", "point", "distance", "name", "flag"
}


TOKEN_SPECIFICATION = [
    ('NUMBER',   r'\d+(\.\d*)?'),           
    ('ASSIGN',   r'='),                     
    ('STRING',   r'\".*?\"|\'.*?\''),       
    ('ID',       r'[A-Za-z_]\w*'),          
    ('LPAREN',   r'\('),                    
    ('RPAREN',   r'\)'),                    
    ('COLON',    r':'),                     
    ('OP',       r'[+%\-*/<>]'),                      
    ('NEWLINE',  r'\n'),                    
    ('SKIP',     r'[ \t]+'),                  
]

def simple_scanner_from_file(input_file, output_file):
    with open(input_file, 'r') as f:
        code = f.read()
    
    tokens = []
    tok_regex = '|'.join('(?P<%s>%s)' % pair for pair in TOKEN_SPECIFICATION)
    
    for mo in re.finditer(tok_regex, code):
        kind = mo.lastgroup
        value = mo.group()
        
        if kind == 'NUMBER':
            value = float(value) if '.' in value else int(value)
        elif kind == 'STRING':
            value = value.strip('"').strip("'")
        elif kind == 'ID':
            if value in KEYWORDS:
                kind = 'KEYWORD'
        elif kind == 'SKIP' or kind == 'NEWLINE':
            continue
         
        tokens.append((kind, value))
    
 
    with open(output_file, 'w') as out:
        for token in tokens:
            out.write(f"{token}\n")
    
    print(f"✅ Tokens written to {output_file}")


 
if __name__ == "__main__":
    simple_scanner_from_file("to.txt", "tokens.txt")
