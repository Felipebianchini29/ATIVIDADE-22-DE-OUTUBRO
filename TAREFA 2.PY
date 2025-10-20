def processar_notas_alternativo():
    try:
        f_aprovados = open("aprovados.txt", 'w', encoding='utf-8')
        f_exame = open("exame.txt", 'w', encoding='utf-8')
        f_reprovados = open("reprovados.txt", 'w', encoding='utf-8')

        with open("notas.txt", 'r', encoding='utf-8') as f_entrada:
            for linha in f_entrada:
                if linha.strip():
                    try:
                        partes = [p.split(': ')[1] for p in linha.strip().split(', ')]
                        nome, n1, n2, n3 = partes[0], float(partes[1]), float(partes[2]), float(partes[3])
                        media = (n1 + n2 + n3) / 3
                        
                        status = ""
                        if media >= 7.0:
                            status, arquivo_saida = "APROVADO", f_aprovados
                        elif media >= 5.0:
                            status, arquivo_saida = "EXAME", f_exame
                        else:
                            status, arquivo_saida = "REPROVADO", f_reprovados
                        
                        linha_final = f"Nome: {nome}, Média: {round(media, 2)}, Status: {status}\n"
                        arquivo_saida.write(linha_final)
                            
                    except Exception:
                        print(f"Aviso: Linha ignorada por erro