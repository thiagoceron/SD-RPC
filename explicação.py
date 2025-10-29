
# EXPLICAÇÃO DO FLUXO DE DADOS (EXEMPLO: MÉTODO SOMAR) 

# 1. O cliente.py digita 10 e 20.
#
# 2. O cliente.py cria um objeto de mensagem (definido em _pb2.py):
#    pedido = calculadora_pb2.PedidoCalculo(a=10, b=20)
#
# 3. O cliente.py chama o método no "Stub" (o dublê do servidor):
#    stub.Somar(pedido)
#
# 4. O CalculadoraStub (código gerado em _pb2_grpc.py) entra em ação.
#
# 5. O Stub "serializa" o objeto 'pedido' (transforma em bytes binários)
#    usando o código do _pb2.py.
#
# 6. O gRPC envia esses bytes pela rede para o 'IP_DO_SERVIDOR:50051'.
#
# 7. O servidor.py (na outra máquina) está escutando. O 'CalculadoraServicer'
#    (código gerado em _pb2_grpc.py) recebe os bytes.
#
# 8. O Servicer "desserializa" os bytes de volta em um objeto 'pedido'
#    usando o código do _pb2.py.
#
# 9. O Servicer chama a função Somar(self, pedido, context) passando o objeto 'pedido'.
#
# 10. A função executa 'resultado = 10 + 20', cria a mensagem de resposta:
#     RespostaCalculo(resultado=30) e a retorna.
#
# 11. O processo se inverte: o Servicer serializa a resposta, envia pela
#     rede, o Stub recebe, desserializa e entrega o objeto de resposta
#     final para o cliente.py, que o imprime na tela.
