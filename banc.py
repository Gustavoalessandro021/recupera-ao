import sqlite3 as sql  
import flet as ft 

def main (page:ft.Page):
    page.title = "Sistema de cadastro"

    def click(e):
         banco = sql.connect('cadastro.db')
         cursor = banco.cursor() 
         cursor.execute("CREATE TABLE IF NOT EXISTS cadastro(nome TEXT NOT NULL,email text NOT NULL,cpf integer NOT NULL, telefone integer NOT NULL)")
         nome1 = nome.value
         email1 = email.value
         cpf1 = cpf.value
         telefone1 = telefone.value
         if nome1 == "":
          page.open(ft.SnackBar(ft.Text("deu erro adicione seu nome")))
          page.update()
         elif email1 =="":
            page.open(ft.SnackBar(ft.Text("deu erro adicione seu email")))
            page.update()
         elif cpf1 =="":
            page.open(ft.SnackBar(ft.Text("deu erro adicione seu cpf")))
            page.update()
         elif telefone1 =="": 
            page.open(ft.SnackBar(ft.Text("deu erro adicione seu  telefone")))
            page.update()
         else:
            page.open(ft.SnackBar(ft.Text("informações inseridas com sucesso")))
            cursor.execute("INSERT INTO cadastro(nome,email,cpf,telefone)VALUES( ?,?,?, ?)", (nome1, email1,cpf1,telefone1)) 
            page.open(ft.SnackBar(ft.Text("informações inseridas com sucesso")))
            page.update()
            banco.commit()
         
    nome = ft.TextField(label="nome",width=200)
    email = ft.TextField(label="email",width=200)
    cpf = ft.TextField(label="cpf",width=200)
    telefone = ft.TextField(label="telefone",width=200)
    confirmar = ft.TextButton("Cadastro", width=200,on_click=click)
# cursor.execute("CREATE TABLE alunos(id INTEGER PRIMARY KEY AUTOINCREMENT, nome text, idade integer,email text )")
# cursor.execute("INSERT INTO alunos(id,nome,idade,email)VALUES(1, 'Juan',17,'juanpedro@gmail.com')") 
# cursor.execute("INSERT INTO alunos(id,nome,idade,email)VALUES(2, 'Arthur',18,'arthurfreitas@gmail.com')") 
# cursor.execute("INSERT INTO alunos(id,nome,idade,email)VALUES(3, 'Gustavo',19,'gustavosilva@gmail.com')") 


# cursor.execute("SELECT * FROM alunos")
# print(cursor.fetchall())

# cursor.execute("SELECT * FROM alunos WHERE id = 2")
# print(cursor.fetchall())
# cursor.execute("UPDATE alunos SET nome = 'Juam' WHERE id = 1 ")
# print(cursor.fetchall())

# cursor.execute("DELETE FROM alunos WHERE id = 3 ")
    page.add(nome,email,cpf,telefone,confirmar)
ft.app(target=main)



