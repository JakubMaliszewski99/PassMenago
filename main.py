import parsing
from storage import init_vault, add_vault_entry, show_vault_entry, list_all_entries, delete_entry

def init():
    init_vault()

def add(name: str):
    add_vault_entry(name)

def get(name: str):
    show_vault_entry(name)

def list_entries():
    list_all_entries()

def delete(name: str):
    delete_entry(name)
    

COMMANDS = {
    "add": add,
    "get": get,
    "list": list_entries,
    "delete": delete,
    "init": init,
}

def main():
    args = parsing.parse_args()

    command_func = COMMANDS.get(args.command)

    if command_func is None:
        print("Unknown command")
        return
    else:
        if hasattr(args, "name"):
            command_func(args.name)
        else:
            command_func()


if __name__ == "__main__":
    main()





