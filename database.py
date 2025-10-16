# database.py
from tinydb import TinyDB

# On crée la base de données (ici dans un fichier JSON)
db = TinyDB('database.json')

# On crée les tables
joueurs_table = db.table('joueurs')
tournois_table = db.table('tournois')
