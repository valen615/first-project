meme_dict = {
    "CRINGE": "Algo extremadamente raro o vergonzoso",
    "LOL": "Una respuesta común a algo gracioso",
    "LMAO": "Es como LOL pero más moderno",
    "SUS": "Alguien sospechoso",
    "RIZZ": "Tener mucha labia",
    "CAP": "Mentira",
    "W": "Algo bueno",
    "L": "Algo malo",
    "TUFF": "algo cool"
}
word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("la palabra no ah sido encontrada")
