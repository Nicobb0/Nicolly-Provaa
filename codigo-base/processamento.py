def validar_grupo(texto):

    texto = texto.strip()
    if not texto:
        return (None, 'Informe o tamanho')

    try:
        tamanho = int(texto)
    except ValueError:
        return (None, 'informe um numero inteiro')

    if tamanho < 1 or tamanho > 8:
        return(None, 'o tamanho tem que estar entre 1 e 8')

    return (tamanho, None)


def filtrar_oficinas(oficinas, tamanho):
    disponiveis = []
    for oficina in oficinas:
        if oficina["aberta"] is True and oficina["vagas"] >= tamanho:
            disponiveis.append(oficina)
    return disponiveis



# 4. Explique uma decisão. Complete os comentários abaixo.

# Trecho que decide a inclusão:
# A oficina deve estar aberta e com vagas disponiveis para a inclusao de tal.

# Robótica e Cinema para um grupo de 4 pessoas:
# Nao teria como ter pessoas no cinema pois, a oficina de cinema nao esta aberta mas a de robotica esta aberta.

# Se precisasse sobrar uma vaga após acomodar o grupo (regra e resultado):
# A regra do grupo passaria a ser se o tamanho for < ou = ao tanto de vagas remanecentes. se nao for nao é possivel adicinoar.