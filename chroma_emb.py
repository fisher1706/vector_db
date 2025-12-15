from chromadb.utils import embedding_functions


default_ef = embedding_functions.DefaultEmbeddingFunction()

name = "Paulo"
emb = default_ef([name])


if __name__ == '__main__':
    print(emb)
