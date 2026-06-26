import chromadb
from Crypto.Cipher import AES
import secrets
import base64

client = chromadb.PersistentClient('./local_chroma_cache')
vault = client.get_or_create_collection('vault')
key = secrets.token_bytes(16)

def encode(x):
    return base64.b64encode(x).decode()

def create_cypher(data):
    cipher = AES.new(key, AES.MODE_EAX)
    ciphertext, tag = cipher.encrypt_and_digest(data)

    return cipher.nonce, ciphertext, tag

def add_to_vault(name, nonce, ciphertext, tag):
    vault.add(
        ids=[name],
        documents=[name], # ChromaDB creates vector embeddings of the searchable site name
        metadatas=[{
            "ciphertext": encode(ciphertext),
            "nonce": encode(nonce),
            "tag": encode(tag)
        }]
    )


if __name__ == '__main__':
    name = input('Enter Name: ')
    data = input("Password? ").encode()
    nonce, ciphertext, tag = create_cypher(data)
    add_to_vault(name, nonce, ciphertext, tag)

    print(f"\n🔒 Success! Optimized, secure record committed for '{name}'.")
    print("Master Key:", encode(key))


