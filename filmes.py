"""
Em Breve nos Cinemas — vitrine estilo "videolocadora" dos lançamentos
previstos para os próximos meses.

Para rodar direto no PyCharm:
    1. Abra esta pasta como projeto.
    2. Configure um ambiente virtual e instale as dependências:
       pip install -r requirements.txt
    3. Rode app.py (botão de play verde) ou "flask run".
    4. Acesse http://127.0.0.1:5000
"""
from datetime import date
from flask import Flask, render_template

app = Flask(__name__)

# ---------------------------------------------------------------------------
# Dados dos filmes.
# Datas e sinopses (escritas com nossas próprias palavras) reunidas a partir
# de anúncios públicos de estúdios e distribuidoras, válidas na data em que
# este site foi montado. Estreias de cinema mudam com frequência — confira
# sempre a data em um site de ingressos antes de sair de casa.
# Nenhum cartaz oficial é usado: os "cartazes" aqui são artes originais em
# SVG, criadas só para este site, sem reproduzir material oficial protegido.
# ---------------------------------------------------------------------------
MOVIES = [
    {
        "id": "coyote-vs-acme",
        "title": "Coyote vs. Acme",
        "release_date": date(2026, 8, 28),
        "genre": "Comédia / Aventura",
        "director": "Dave Green",
        "cast": "John Cena, Will Forte, Lana Condor",
        "synopsis": (
            "Depois de décadas de armadilhas fracassadas contra o "
            "Papa-Léguas, o Coiote decide contra-atacar: processa a Acme "
            "Corporation na justiça, contratando um advogado desajeitado "
            "para enfrentar a poderosa empresa em um tribunal onde "
            "ninguém esperava vê-lo."
        ),
        "poster_theme": "sunny",
    },
    {
        "id": "ursinho-pooh-sangue-e-mel-3",
        "title": "Ursinho Pooh: Sangue e Mel 3",
        "release_date": date(2026, 9, 3),
        "genre": "Terror",
        "director": "Scott Chambers",
        "cast": "Elenco a confirmar",
        "synopsis": (
            "Terceiro capítulo da franquia de terror que reimagina os "
            "personagens do Bosque dos Cem Acres como criaturas "
            "sanguinárias, trazendo novos rostos ao grupo de monstros e "
            "prometendo um massacre ainda mais brutal que os anteriores."
        ),
        "poster_theme": "midnight",
    },
    {
        "id": "a-queda-2-no-limite",
        "title": "A Queda 2: No Limite",
        "release_date": date(2026, 9, 24),
        "genre": "Suspense / Aventura",
        "director": "Michael e Peter Spierig",
        "cast": "Harriet Slater, Arsema Thomas, Tom Brittney",
        "synopsis": (
            "Ainda de luto pela morte da irmã, Jax se aproxima de Luce "
            "para escalar uma montanha no Sudeste Asiático. Um "
            "deslizamento repentino as deixa presas a centenas de metros "
            "de altura, transformando a homenagem em uma luta "
            "desesperada pela sobrevivência."
        ),
        "poster_theme": "storm",
    },
    {
        "id": "se-eu-fosse-voce-3",
        "title": "Se Eu Fosse Você 3",
        "release_date": date(2026, 10, 8),
        "genre": "Comédia",
        "director": "Anita Barbosa",
        "cast": "Glória Pires, Tony Ramos, Cleo Pires, Rafael Infante",
        "synopsis": (
            "Duas décadas após a última troca de corpos, Cláudio e "
            "Helena veem a história se repetir quando o mesmo fenômeno "
            "inexplicável atinge a filha do casal e o marido dela, "
            "obrigando toda a família a aprender, de forma literal, a "
            "se colocar no lugar do outro."
        ),
        "poster_theme": "candy",
    },
    {
        "id": "street-fighter",
        "title": "Street Fighter",
        "release_date": date(2026, 10, 16),
        "genre": "Ação",
        "director": "Kitao Sakurai",
        "cast": "Andrew Koji, Noah Centineo, Callina Liang, Jason Momoa",
        "synopsis": (
            "Ambientado em 1993, reúne lutadores rivais convocados para "
            "um torneio mundial de artes marciais que esconde uma "
            "conspiração perigosa, forçando-os a enfrentar não apenas "
            "adversários poderosos, mas também fantasmas do próprio "
            "passado."
        ),
        "poster_theme": "arena",
    },
]


@app.route("/")
def index():
    today = date.today()
    # ordena por data de estreia, sempre a partir de hoje
    movies_sorted = sorted(MOVIES, key=lambda m: m["release_date"])
    return render_template("index.html", movies=movies_sorted, today=today)


if __name__ == "__main__":
    app.run(debug=True)