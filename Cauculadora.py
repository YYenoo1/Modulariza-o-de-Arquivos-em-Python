import operações

opção=0

while opção !=5:
    print('CAUCULADORA')
    print('1 - Adição')
    print('2 - Subtração')
    print('3 - Multiplicação')
    print('4 - Divisão')
    print('5 - Sair')

    opção = int(input('Escolha a opção: '))

    match opção:
        case 1:
            n1=float(input('entre com n1: '))
            n2=float(input('entre com n2: ')) 
            resultado = operações.somar(n1, n2)
            print(resultado)

            with open('cauculos1.txt', 'a',encoding='utf-8') as arq:
                arq.write(str(n1) + ' + ' + str(n2) + ' = ' + str(resultado) + '\n')

        case 2:
            n1=float(input('entre com n1: '))
            n2=float(input('entre com n2: ')) 
            resultado = operações.subtrair(n1, n2)
            print(resultado)

            with open('cauculos1.txt', 'a',encoding='utf-8') as arq:
                arq.write(str(n1) + ' + ' + str(n2) + ' = ' + str(resultado) + '\n')

        case 3:
            n1=float(input('entre com n1: '))
            n2=float(input('entre com n2: ')) 
            resultado = operações.multiplicar(n1, n2)
            print(resultado)

            with open('cauculos1.txt', 'a',encoding='utf-8') as arq:
                arq.write(str(n1) + ' + ' + str(n2) + ' = ' + str(resultado) + '\n')

        case 4:
            n1=float(input('entre com n1: '))
            n2=float(input('entre com n2: ')) 
            
            resultado = operações.dividir (n1, n2)

            if resultado is None:
                print ('Não pode dividir por zero')
            else:
                print(resultado)

            with open('cauculos1.txt', 'a',encoding='utf-8') as arq:
                arq.write(str(n1) + ' + ' + str(n2) + ' = ' + str(resultado) + '\n')

        case 5:
            print('Saindo...')

        case _:
            print('Opção inválida')



