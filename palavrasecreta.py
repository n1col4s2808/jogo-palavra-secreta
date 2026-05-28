palavra = 'veloz'
letras_acertadas = ''  # guarda as letras já acertadas
tentativas = 0

while True:
    letra = input('Digite uma letra: ').lower()

    # valida se digitou mais de uma letra
    if len(letra) > 1:
        print('Digite apenas uma letra')
        continue
    # verifica se a letra já foi tentada
    if letra in letras_acertadas:
        print('Essa letra já foi digitada, digite outra')
        continue

    tentativas += 1

    # adiciona a letra nas acertadas se estiver na palavra
    
    if letra in palavra:
        letras_acertadas += letra

    # constrói o resultado com letras reveladas e *
    resultado = ''

    for letra_secreta in palavra:
        if letra_secreta in letras_acertadas:
            resultado += letra_secreta
        else:
            resultado += '*'
    print(resultado)
    
    # verifica se o jogador acertou todas as letras
    if letras_acertadas == palavra:
        print('Você acertou!')
        print(f'Você teve {tentativas} tentativas')
        break