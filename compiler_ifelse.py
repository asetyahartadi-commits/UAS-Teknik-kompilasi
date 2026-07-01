import re

class SimpleCompiler:
    def __init__(self, source_code):
        self.source_code = source_code
        self.label_count = 1

    def lexical_analysis(self):
        pattern = r'if|else|==|>=|<=|>|<|=|\(|\)|\{|\}|[a-zA-Z_]\w*|\d+'
        tokens = re.findall(pattern, self.source_code)
        return tokens

    def syntax_analysis(self, tokens):
        try:
            if tokens[0] != "if":
                raise SyntaxError("Program harus diawali dengan if")

            condition_start = tokens.index("(") + 1
            condition_end = tokens.index(")")

            condition = tokens[condition_start:condition_end]

            first_open = tokens.index("{")
            first_close = tokens.index("}")

            if_body = tokens[first_open+1:first_close]

            else_index = tokens.index("else")

            second_open = tokens.index("{", else_index)
            second_close = tokens.index("}", second_open)

            else_body = tokens[second_open+1:second_close]

            ast = {
                "type": "IfElse",
                "condition": condition,
                "if_body": if_body,
                "else_body": else_body
            }

            return ast

        except:
            raise SyntaxError("Struktur If-Else tidak valid")

    def semantic_analysis(self, ast):

        if len(ast["condition"]) != 3:
            raise Exception("Kondisi tidak valid")

        variable = ast["condition"][0]

        if not variable.isidentifier():
            raise Exception("Nama variabel tidak valid")

        return True

    def generate_TAC(self, ast):

        label_else = f"L{self.label_count}"
        self.label_count += 1

        label_end = f"L{self.label_count}"
        self.label_count += 1

        condition = " ".join(ast["condition"])
        if_body = " ".join(ast["if_body"])
        else_body = " ".join(ast["else_body"])

        tac = []

        tac.append(f"ifFalse {condition} goto {label_else}")
        tac.append(if_body)
        tac.append(f"goto {label_end}")
        tac.append(f"{label_else}:")
        tac.append(else_body)
        tac.append(f"{label_end}:")

        return "\n".join(tac)

# Program utama
source_code = "if ( x > 5 ) { y = 1 } else { y = 0 }"

compiler = SimpleCompiler(source_code)

print("=== ANALISIS LEKSIKAL ===")
tokens = compiler.lexical_analysis()
print(tokens)

print("\n=== ANALISIS SINTAKSIS (AST) ===")
ast = compiler.syntax_analysis(tokens)
print(ast)

print("\n=== ANALISIS SEMANTIK ===")
compiler.semantic_analysis(ast)
print("Semantik valid")

print("\n=== THREE ADDRESS CODE ===")
print(compiler.generate_TAC(ast))