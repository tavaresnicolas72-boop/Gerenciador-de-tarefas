import pyodbc

conexao = pyodbc.connect(
 "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=vicotreinamentosalunos.mssql.somee.com;"
    "DATABASE=vicotreinamentosalunos;"
    "UID=RonanVico02_SQLLogin_2;"
    "PWD=rsolnd41zc;"
)
cursor = conexao.cursor()

nome_produto = "todynho"
comando = f"DELETE FROM Vendas WHERE nome_produto = '{nome_produto}' "
cursor.execute(comando)
conexao.commit()



cursor.close()
conexao.close()

# CREATE
# nome_produto = "chocolate"
# valor = 10
# comando = f'INSERT INTO vendas (nome_produto, valor) VALUES ("{nome_produto}", {valor})'
# cursor.execute(comando, (nome_produto, valor))
# #conexao.commit()
# resultado = cursor.fetchall()

# READ
#comando = f'select * from Vendas '
#cursor.execute(comando)
#resultado = cursor.fetchall()
#print(resultado)

# UPDATE
#nome_produto = "todynho"
#valor = 6
#comando = f"UPDATE Vendas SET valor = {valor} WHERE nome_produto = '{nome_produto}' "
#cursor.execute(comando)
#conexao.commit()

# DELETE
#nome_produto = "todynho"
#comando = f"DELETE FROM Vendas WHERE nome_produto = '{nome_produto}' "
#cursor.execute(comando)
#conexao.commit()



