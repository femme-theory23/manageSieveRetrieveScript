from sievelib.managesieve import Client

EMAIL = input("EMAIL: ").strip()
PASS = input("APP PASS:").strip()

OUTPUT_FILENAME = "active.sieve"

client = Client("mailserver.purelymail.com", 4190)

if client.connect(login=EMAIL, password=PASS, starttls=True, authmech="PLAIN"):
    print("Login Success!")

    active, scripts = client.listscripts()
    print("Active Script:", active)

    if active:
        if isinstance(active, bytes):
            active = active.decode('utf-8')

        content = client.getscript(active)

        if content:
            if isinstance(content, bytes):
                content = content.decode('utf-8')

            with open(OUTPUT_FILENAME, "w", encoding="utf-8") as f:
                f.write(content)

            print("Successfully written content to", OUTPUT_FILENAME)
else:
    print("Login failed with error:", client.errmsg)