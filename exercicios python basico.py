def exercicio1 ():

 nome = input('Qual e o seu nome :')
 idade = input('Qual e a sua idade :')
 print (f'Ola  {nome} voce tem {idade} anos')

def exercicio2 (): 

 n1 = float(input (f'Me fale um numero? :'))
 n2 = float(input (f'Me fale outro numero? : '))
 t = n1 + n2
 print (f'A soma entre {n1} mais {n2} ficou {t}')

def exercicio3 ():
  
 c = float(input('Me fale uma temperatura em graus celsius :'))
 f = ( c * 9 / 5 ) + 32
 print (f'A temperatura em graus celsius e {c}°C e em fahrenheit ficou {f}°F\n')

def menu ():
 print(' Exercicio 1')
 print(' Exercicio 2')
 print(' Exercicio 3\n')

 opcao = input('escolha um exercicio :')
 
 print ()

 if opcao == '1':
  exercicio1()
 elif opcao == '2':
  exercicio2()
 elif opcao == '3':
  exercicio3()
 else :
  print ('opcao nao existe')


menu()