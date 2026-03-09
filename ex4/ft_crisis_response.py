def main() -> None:
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")
    print("CRISIS ALERT: Attempting access to 'lost_archive.txt'...")
    try:
        with open("lost_archive.txt", "r") as f:
            f.read()
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")
        print("STATUS: Crisis handled, system stable")
    print("\nCRISIS ALERT: Attempting access to "
          "'classified_vault.txt'...")
    try:
        with open("classified_vault.txt", "r") as f:
            f.read()
    except PermissionError:
        print("RESPONSE: Security protocols deny access")
        print("STATUS: Crisis handled, security maintained")
    except FileNotFoundError:
        print("RESPONSE: Security protocols deny access")
        print("STATUS: Crisis handled, security maintained")
    print("\nROUTINE ACCESS: Attempting access to "
          "'standard_archive.txt'...")
    try:
        with open("standard_archive.txt", "r") as f:
            dt = f.read()
            print(f"SUCCESS: Archive recovered - ``{dt}''")
            print("STATUS: Normal operations resumed")
    except Exception as e:
        print(f"UNEXPECTED ERROR: {e}")
    print("\nAll crisis scenarios handled successfully. Archives secure.")


if __name__ == "__main__":
    main()
