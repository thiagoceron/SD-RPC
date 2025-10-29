import grpc
from concurrent import futures
import time
import math

# Importa as classes que foram geradas automaticamente pelo compilador do gRPC
import calculadora_pb2
import calculadora_pb2_grpc

# Ela deve implementar todos os métodos definidos no .proto
class Calculadora(calculadora_pb2_grpc.CalculadoraServicer):

    def Registrar(self, request, context):
        nome_cliente = request.nome
        print(f"--- [ {nome_cliente} ] entrou no servidor. ---")
        return calculadora_pb2.RespostaRegistro(
            mensagem=f"Bem-vindo(a), {nome_cliente}! Você está conectado."
        )

    def Somar(self, request, context):
        print(f"Recebi Somar: a={request.a}, b={request.b}")
        resultado = request.a + request.b
        return calculadora_pb2.RespostaCalculo(resultado=resultado)


    def Dividir(self, request, context):
        print(f"Recebi Dividir: a={request.a}, b={request.b}")
        
        # Envia um código de erro específico para o cliente se a lógica falhar
        if request.b == 0:
            context.set_code(grpc.StatusCode.INVALID_ARGUMENT)
            context.set_details('Divisão por zero não é permitida!')
            return calculadora_pb2.RespostaDivisao()
        
        resultado = request.a / request.b
        return calculadora_pb2.RespostaDivisao(resultado=resultado)

    # Server-Streaming Fibonacci
    def GerarFibonacci(self, request, context):
        print(f"Recebi GerarFibonacci: count={request.quantidade}")
        a, b = 0, 1
        for _ in range(request.quantidade):
            # 'yield' envia uma resposta de volta ao cliente, mantendo a conexão aberta
            yield calculadora_pb2.RespostaFibonacci(numero=a)
            a, b = b, a + b
            time.sleep(0.1) 
        print("Streaming de Fibonacci concluído.")

    def CalcularMedia(self, request_iterator, context):
        print("Recebendo stream de números para calcular a média...")
        count = 0
        total = 0
        
        # Itera sobre o 'request_iterator' para receber o stream do cliente
        for request in request_iterator:
            print(f"  Recebi número: {request.numero}")
            total += request.numero
            count += 1
            time.sleep(0.1)

        resultado = (total / count) if count > 0 else 0.0
        
        print(f"Stream do cliente concluído. Média = {resultado}")
        # Retorna uma única resposta após o stream do cliente terminar
        return calculadora_pb2.RespostaMedia(resultado=resultado)


def iniciar_servidor():
    # Cria o servidor gRPC com um pool de threads para atender múltiplos clientes
    servidor = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    
    # Registra nossa classe 'Calculadora' no servidor
    calculadora_pb2_grpc.add_CalculadoraServicer_to_server(Calculadora(), servidor)
    
    porta = '50051'
    # Define a porta e escuta em todas as interfaces de rede ([::])
    servidor.add_insecure_port(f'[::]:{porta}')
    
    servidor.start()
    print(f"Servidor gRPC (Calculadora) rodando na porta {porta}...")
    
    # Mantém o servidor rodando
    try:
        while True:
            time.sleep(86400)
    except KeyboardInterrupt:
        print("Servidor parando...")
        servidor.stop(0)

if __name__ == '__main__':
    iniciar_servidor()