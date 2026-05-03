import mysql.connector
from werkzeug.security import generate_password_hash

print("Conectando ao MySQL...")

try:
    conn = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="admin",
        auth_plugin='mysql_native_password'
    )

    cursor = conn.cursor()

    # Criando o novo banco de dados do projeto
    cursor.execute("DROP DATABASE IF EXISTS projeto_capilar")
    cursor.execute("CREATE DATABASE projeto_capilar")
    cursor.execute("USE projeto_capilar")

    # 1. Tabela de Clientes (Onde vai cair o CPF, CEP e E-mail falso)
    cursor.execute("""
    CREATE TABLE clientes (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nome_completo VARCHAR(100) NOT NULL,
        email VARCHAR(100) NOT NULL,
        cpf VARCHAR(14) NOT NULL,
        cep VARCHAR(9) NOT NULL,
        data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # 2. Tabela de Admin (Para você conseguir logar e ver quem "comprou")
    cursor.execute("""
    CREATE TABLE usuarios (
        nickname VARCHAR(20) PRIMARY KEY,
        nome VARCHAR(50) NOT NULL,
        senha VARCHAR(255) NOT NULL
    )
    """)

    # Criando um usuário admin para você apresentar o trabalho
    # A senha aqui é 'admin' criptografada para o banco
    senha_admin = generate_password_hash("admin")
    cursor.execute(
        "INSERT INTO usuarios (nickname, nome, senha) VALUES (%s, %s, %s)",
        ("admin", "Administrador Cariani", senha_admin)
    )

    conn.commit()
    print("Banco 'projeto_capilar' criado com sucesso! Próxima parada: Shape Capilar.")

except mysql.connector.Error as err:
    print(f"Erro no MySQL: {err}")
finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
        print("Conexão encerrada.")