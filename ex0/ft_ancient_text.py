def main() -> None:
    try:
        f = open("ancient_fragment.txt", "r")
        content = f.read()
        print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")
        print("Accessing Storage Vault: ancient_fragment.txt")
        print("Connection established...\n")
        print("RECOVERED DATA:")
        print(content + "\n")
        print("Data recovery complete. Storage unit disconnected.")
        f.close()
    except FileNotFoundError:
        print("ERROR: Storage vault not found. Run data generator first.")


if __name__ == "__main__":
    main()
