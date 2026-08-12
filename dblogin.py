import mysql.connector
import random
import string

#conectando com o banco de dados
db = mysql.connector.connect(
    host = 'Localhost',
    user = 'root',
    password = '',
    database = 'pim_2'
)
cursor = db.cursor(buffered=True)

#------------------------------------------------- LOGIN

def login(email, senha):
    cursor.execute("SELECT senha FROM `cad_alunos` WHERE email = %(email)s", ({'email': email}))
    msg = cursor.fetchone()

    if msg == None:
        return False
    else:
        if msg[0] == senha:
            return True
 
        
#------------------------------------------------- CADASTRO
def autenticacao(email, senha, senhaC):
    if "@gmail.com" in email:
        if senha == senhaC:
            c1 = c2 = c3 = c4 = False
            for i in senha: 
                if i in "!@#$%^&*()-+=[]\{}|;':\",./<>?":
                    c1 = True
                if i in senha.upper():
                    c2 = True
                if i.isdigit():
                    c3 = True
                if len(senha) >= 6:
                    c4 = True

            if c1 and c2 and c3 and c4:
                return True
    else:
        return False

def gerar_Ra():
    letras = ''.join(random.choices(string.ascii_uppercase, k=2))
    numeros = ''.join(random.choices(string.digits, k=4))          
    return letras + numeros


def cadastro(email, senha):
    ra = gerar_Ra()
    sql = "INSERT INTO cad_alunos(Ra, email, senha) VALUES (%s, %s, %s)"
    val = (ra, email, senha)
    cursor.execute(sql, val)
    db.commit()

    return "Cadastro realizado com sucesso"
