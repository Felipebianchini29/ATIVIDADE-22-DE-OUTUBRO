def processar_exames():
    
    try:
        with open("exame.txt", 'r', encoding='utf-8') as f:
            alunos_em_exame = f.readlines()
    except FileNotFoundError:
        print("ERRO: O arquivo 'exame.txt' não foi encontrado. Execute a parte 2 do algoritmo.")
        return

    if not alunos_em_exame:
        print("Nenhum aluno no arquivo 'exame.txt' para processar.")
        return

    print("\n--- Processamento de Notas de Exame ---\n")

    for linha in alunos_em_exame:
        if not linha.strip():
            continue

        try:
            partes = linha.strip().split(', ')
            nome = partes[0].split(': ')[1]
            media_anterior_str = partes[1].split(': ')[1]
            media_anterior = float(media_anterior_str)
            
            while True:
                try:
                    nota_exame = float(input(f"Digite a nota do exame para {nome} (Média Anterior: {media_anterior_str}): "))
                    if 0 <= nota_exame <= 10: 
                        break
                    else:
                        print("A nota deve ser entre 0 e 10.")
                except ValueError:
                    print("Entrada inválida. Digite um número para a nota.")
            
            media_final = (media_anterior + nota_exame) / 2
            
            if media_final >= 5.0:
                resultado = "APROVADO após exame"
                arquivo_destino = "aprovados.txt"
            else:
                resultado = "REPROVADO após exame"
                arquivo_destino = "reprovados.txt"

            linha_saida = f"Nome: {nome}, Média Final: {round(media_final, 2)}, Status: {resultado}\n"

            with open(arquivo_destino, 'a', encoding='utf-8') as f_saida:
                f_saida.write(linha_saida)
                
            print(f"Resultado de {nome} salvo em {arquivo_destino} como: {resultado}\n")

        except Exception:
            print(f"Aviso: Linha ignorada por erro de formato: {linha.strip()}")

processar_exames()