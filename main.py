from flask import Flask
import random
app = Flask(__name__)

fatos = ["A maioria das pessoas que sofre de dependência tecnológica sente um forte estresse quando fica fora da área de cobertura de rede ou não pode usar seus dispositivos",
         "De acordo com um estudo realizado em 2018, mais de 50% das pessoas entre 18 e 34 anos se consideram dependentes de seus smartphones.",
         "O estudo da dependência tecnológica é uma das áreas mais relevantes da pesquisa científica moderna",
         "Segundo um estudo de 2019, mais de 60% das pessoas respondem a mensagens de trabalho em seus smartphones dentro de 15 minutos após sair do trabalho",
         "Uma forma de combater a dependência tecnológica é buscar atividades que tragam prazer e melhorem o humor",
         "As redes sociais têm pontos positivos e negativos, e devemos estar atentos a ambos ao utilizar essas plataformas"]

@app.route("/")
def hello_world():
    return '<h1>Hello, World!</h1> \n <a href="/doom">Doom</a> \n <a href="/fatos">Fatos Aleatórios</a> \n <a href="https://github.com/italo-gadelha">Ítalo Gadelha</a>'

@app.route("/doom")
def doom():
    return '<iframe src="https://thedoggybrad.github.io/doom_on_js-dos/" allowfullscreen></iframe> \n <a href="/">Voltar</a>'

@app.route("/fatos")
def fatos_aleatorios():
    return f'<p>{random.choice(fatos)}</p> \n <a href="/">Voltar</a>'

app.run(debug=True)
