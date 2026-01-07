from cryptography.fernet import Fernet

# COLLEZ ICI LA CLÉ GÉNÉRÉE À L'ÉTAPE 1
FERNET_KEY = b'vS7H2lM8p5WvU_J3_N9T4K1L7m_Q9z_R6B1C2D3E4F5='

def generate_license_string(machine_id, expiry_date):
    f = Fernet(FERNET_KEY)
    data = f"{machine_id}|{expiry_date}"
    license_token = f.encrypt(data.encode())
    return license_token.decode()

print("--- GÉNÉRATEUR DE LICENCE ---")
m_id = input("Entrez le Machine ID du client : ")
exp = input("Entrez la date d'expiration (AAAA-MM-JJ) : ")
cle = generate_license_string(m_id, exp)

print("\nVoici la clé à envoyer au client :\n")
print(cle)