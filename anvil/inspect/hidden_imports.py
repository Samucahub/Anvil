def generate_hidden_imports(imports, declared):
    hidden = set()

    for imp in imports:
        if imp in declared:
            hidden.add(imp)

    return hidden
