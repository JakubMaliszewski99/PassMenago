import json
from getpass import getpass
from pathlib import Path
from crypto import encrypt, decrypt

VAULT_FILE = Path("vault.json")

def init_vault():
    if VAULT_FILE.exists():
        print("Vault already exists...")
        return
    
    master = getpass("Set master password: ")
    confirm = getpass("Confirm: ")

    if master != confirm:
        print("Passwords do not match")
        return
    
    save_vault({}, master)
    print("Vault initialized.")

def load_vault(password: str):
    if not VAULT_FILE.exists():
        raise FileNotFoundError("Vault does not exist. Run init first.")
    
    blob = VAULT_FILE.read_bytes()
    
    try:
        decrypted = decrypt(blob, password)
    except Exception:
        raise ValueError("Invalid master password")
    
    return json.loads(decrypted.decode())

def save_vault(data: dict, password: str):
    raw = json.dumps(data).encode()
    encrypted = encrypt(raw, password)

    VAULT_FILE.write_bytes(encrypted)

def add_vault_entry(name: str):
    master = getpass("Master password: ")
    
    vault = load_vault(master)

    password = getpass("Password: ")
    vault[name] = password

    save_vault(vault, master)

    print(f"Saved entry for: {name}")

def show_vault_entry(name:str):
    master = getpass("Master password: ")

    vault = load_vault(master)

    password = vault.get(name)

    if password is None:
        print("Entry does not exist")
        return
    
    print(password)

    return

def list_all_entries():
    master = getpass("Master password: ")

    vault = load_vault(master)

    for key in vault.keys():
        print(key)

    return

def delete_entry(name):
    master = getpass("Master password: ")

    vault = load_vault(master)

    if name not in vault:
        print("Entry does not exist.")
        return
    
    del vault[name]

    save_vault(vault, master)

    print(f"Deleted: {name}")

    return


