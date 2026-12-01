from werkzeug.security import generate_password_hash
from db import crear_usuario_db

def main():
    print("--- Crear Usuario para API ---")
    username = input("Username: ").strip()
    password = input("Password: ").strip()
    rol = input("Rol (admin / editor): ").strip().lower()

    if rol not in ["admin", "editor"]:
        print("Error: El rol debe ser 'admin' o 'editor'.")
        return

    password_hash = generate_password_hash(password)
    try:
        crear_usuario_db(username, password_hash, rol)
        print(f"Usuario '{username}' ({rol}) creado con éxito.")
    except Exception as e:
        print("Error al crear usuario:", e)

if __name__ == "__main__":
    main()
