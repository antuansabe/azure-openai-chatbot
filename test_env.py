import os
from dotenv import load_dotenv

load_dotenv()

print("=" * 60)
print("VERIFICACIÓN DE VARIABLES .ENV")
print("=" * 60)

endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
key = os.getenv("AZURE_OPENAI_KEY")
deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")
version = os.getenv("AZURE_OPENAI_API_VERSION")

print(f"\n1. ENDPOINT: {endpoint}")
print(f"2. KEY: {'*' * 20 if key else 'NO ENCONTRADA'}")
print(f"3. DEPLOYMENT: {deployment}")
print(f"4. API_VERSION: {version}")

if endpoint and key and deployment and version:
    print("\n✅ Todas las variables están configuradas correctamente")
    url = f"{endpoint}/openai/deployments/{deployment}/chat/completions?api-version={version}"
    print(f"\n📍 URL completa:\n{url}")
else:
    print("\n❌ Faltan variables en .env")
