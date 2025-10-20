def coletar_e_salvar_notas():
    nome_aluno = input("Digite o nome do aluno: ")
    
    try:
        nota1 = float(input("Digite a Nota 1: "))
        nota2 = float(input("Digite a Nota 2: "))
        nota3 = float(input("Digite a Nota 3: "))
        
    except ValueError:
        print("\nERRO: Por favor, digite notas válidas (números).")
        return

    dados_formatados = f"Nome: {nome_aluno}, Nota 1: {nota1}, Nota 2: {nota2}, Nota 3: {nota3}\n"

    nome_arquivo = "notas.txt"
    try:
        with open(nome_arquivo, 'a', encoding='utf-8') as arquivo:
            arquivo.write(dados_formatados)
        
        print(f"\nDados de '{nome_aluno}' salvos com sucesso em {nome_arquivo}")
        
    except IOError:
        print(f"\nERRO: Não foi possível escrever no arquivo {nome_arquivo}.")

coletar_e_salvar_notas()