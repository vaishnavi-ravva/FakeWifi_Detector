import socket

print("=" * 55)
print("        FAKE WIFI / PHISHING DETECTOR")
print("=" * 55)

safe_domains = [
    "google.com",
    "github.com",
    "microsoft.com",
    "openai.com"
]

print("\nChecking Secure Connections...\n")

for domain in safe_domains:

    try:
        ip = socket.gethostbyname(domain)

        print(f"Website : {domain}")
        print(f"IP Addr : {ip}")

        # Simple phishing/fake check
        if "192.168" in ip or "127." in ip:
            print("[WARNING] Possible Fake Redirect Detected")
        else:
            print("[SAFE] Legitimate Connection")

        print("-" * 40)

    except:
        print(f"Could not connect to {domain}")

print("=" * 55)
print("Security Scan Completed")
print("=" * 55)