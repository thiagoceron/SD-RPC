import grpc
import time

# Importa as classes que foram geradas 
import calculadora_pb2
import calculadora_pb2_grpc


def chamar_somar(stub):
    print("\n--- Somar ---")
    a = int(input("Digite o número A: "))
    b = int(input("Digite o número B: "))
    # 1. Cria a mensagem de requisição (PedidoCalculo)
    request = calculadora_pb2.PedidoCalculo(a=a, b=b)
    # 2. Chama o método RPC no 'stub' 
    response = stub.Somar(request)
    print(f"Resposta do Servidor: {response.resultado}")

def chamar_dividir(stub):
    print("\n--- Dividir ---")
    a = int(input("Digite o número A: "))
    b = int(input("Digite o número B: "))
    request = calculadora_pb2.PedidoCalculo(a=a, b=b)
    
    try:
        response = stub.Dividir(request)
        print(f"Resposta do Servidor: {response.resultado}")
    except grpc.RpcError as e:
        # Captura e exibe erros vindos do servidor
        print(f"ERRO DO SERVIDOR: {e.details()}")

def chamar_fibonacci(stub):
    print("\n--- Fibonacci (Streaming do Servidor) ---")
    n = int(input("Quantos números da sequência de Fibonacci você quer? "))
    request = calculadora_pb2.PedidoFibonacci(quantidade=n)
    
    print("Recebendo stream do servidor...")
    # A resposta é um iterador; o loop 'for' recebe cada item do stream
    responses = stub.GerarFibonacci(request)
    for response in responses:
        print(f"  Número da sequência: {response.numero}")
    print("Stream do servidor concluído.")

def gerar_numeros_para_media():
    """Esta é uma função geradora que produz o stream do cliente"""
    print("Você está enviando um stream. Digite 'fim' para parar.")
    
    while True:
        entry = input("  Número: ")
        if entry.lower() == 'fim':
            break # Termina o gerador, fechando o stream
        try:
            number = int(entry)
            # 'yield' envia este item para o stream do cliente
            yield calculadora_pb2.PedidoNumero(numero=number)
        except ValueError:
            print("Entrada inválida. Digite um número ou 'fim'.")

def chamar_media(stub):
    print("\n--- Média (Streaming do Cliente) ---")
    
    # Passa o gerador (o stream) diretamente para o método do stub
    request_iterator = gerar_numeros_para_media()
    response = stub.CalcularMedia(request_iterator)
    
    print(f"Stream do cliente concluído.")
    print(f"Resposta do Servidor (Média): {response.resultado}")


def rodar_cliente():
    # Este endereço deve ser 'localhost:50051' ou o 'IP_DO_SERVIDOR:50051'
    endereco_servidor = 'localhost:50051'
    
    # Cria um canal de comunicação com o servidor
    with grpc.insecure_channel(endereco_servidor) as canal:
        # Cria o 'Stub' (o objeto que faz as chamadas remotas)
        stub = calculadora_pb2_grpc.CalculadoraStub(canal)
        
        #LÓGICA DE REGISTRO 
        print("--- Conectando ao Servidor de Calculadora ---")
        nome_cliente = input("Por favor, digite seu nome: ")
        
        reg_request = calculadora_pb2.PedidoRegistro(nome=nome_cliente)
        
        try:
            # Chama o RPC 'Registrar' para se anunciar ao servidor
            reg_response = stub.Registrar(reg_request)
            print(f"\nResposta do Servidor: {reg_response.mensagem}\n")
        except grpc.RpcError as e:
            print(f"Não foi possível conectar: {e.details()}")
            return # Sai do programa se não conseguir registrar
        
        # MENU PRINCIPAL
        while True:
            print("\n===============================")
            print(f"Calculadora de {nome_cliente}")
            print("Escolha uma operação gRPC:")
            print("  1: Somar")
            print("  2: Dividir")
            print("  3: Fibonacci (Streaming do Servidor)")
            print("  4: Média (Streaming do Cliente)")
            print("  s: Sair")
            print("===============================")
            choice = input("Opção: ")
            
            if choice == '1':
                chamar_somar(stub)
            elif choice == '2':
                chamar_dividir(stub)
            elif choice == '3':
                chamar_fibonacci(stub)
            elif choice == '4':
                chamar_media(stub)
            elif choice.lower() == 's':
                print(f"Até logo, {nome_cliente}!")
                break
            else:
                print("Opção inválida.")

if __name__ == '__main__':
    rodar_cliente()