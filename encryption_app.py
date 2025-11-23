from cryptography.fernet import Fernet


def generate_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)
    print("✅ Key generated and saved to 'secret.key'.")



def load_key():
    try:
        with open("secret.key", "rb") as key_file:
            return key_file.read()
    except FileNotFoundError:
        print("❌ No key found! Please generate a key first.")
        return None


def encrypt_message(message):
    key = load_key()
    if not key:
        return
    fernet = Fernet(key)
    encrypted = fernet.encrypt(message.encode())
    print("\n🔒 Encrypted message:")
    print(encrypted.decode())



def decrypt_message(encrypted_message):
    key = load_key()
    if not key:
        return
    fernet = Fernet(key)
    try:
        decrypted = fernet.decrypt(encrypted_message.encode())
        print("\n🔓 Decrypted message:")
        print(decrypted.decode())
    except Exception:
        print("❌ Decryption failed! Wrong key or message.")



def main():
    while True:
        print("\n=== ENCRYPTION / DECRYPTION TOOL ===")
        print("1. Generate Key")
        print("2. Encrypt a Message")
        print("3. Decrypt a Message")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            generate_key()
        elif choice == "2":
            message = input("Enter message to encrypt: ")
            encrypt_message(message)
        elif choice == "3":
            encrypted_message = input("Enter message to decrypt: ")
            decrypt_message(encrypted_message)
        elif choice == "4":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()