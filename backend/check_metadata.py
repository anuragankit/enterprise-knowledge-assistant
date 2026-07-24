import pickle

with open("faiss_index/metadata.pkl", "rb") as f:
    metadata = pickle.load(f)

print(metadata[0])
