print("=-="*15)
print("CONTROLE DE ESTOQUE")
print("=-="*15)
nome_produto=input("Digite o nome do produto: ")
quantidade=int(input("Digite a quantidade em estoque: "))
if quantidade<=5:
 print("ALERTA! Estoque baixo para o produto",nome_produto)
elif quantidade<=10:
 print("Estoque razoável para o produto",nome_produto)
else:
 print("Estoque suficiente para o produto",nome_produto)