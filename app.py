from flask import Flask, render_template

app = Flask(__name__)

livros = [
    {
        "isbn": "9788575228289",
        "titulo": "Python para Iniciantes",
        "autor": "João Silva",
        "ano_publicacao": 2022
    },
    {
        "isbn": "9788539901234",
        "titulo": "Flask na Prática",
        "autor": "Maria Souza",
        "ano_publicacao": 2023
    }
]

@app.route('/')
def home():
    return render_template('index.html', livros=livros)

if __name__ == '__main__':
    app.run(debug=True)