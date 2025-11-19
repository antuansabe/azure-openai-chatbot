"""
Chatbot con Azure OpenAI usando REST API
Proyecto 3 - Portfolio Azure AI
"""

import os
import requests
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# Configuración Azure OpenAI
ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
API_KEY = os.getenv("AZURE_OPENAI_KEY")
DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")
API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION")

# Construir URL completa
url = f"{ENDPOINT}/openai/deployments/{DEPLOYMENT}/chat/completions?api-version={API_VERSION}"

# Headers para autenticación
headers = {
    "Content-Type": "application/json",
    "api-key": API_KEY
}

def chat(user_message):
    """Envía mensaje al chatbot y retorna respuesta"""
    
    # Preparar datos para la API
    data = {
        "messages": [
            {"role": "system", "content": "Eres un asistente útil y amigable."},
            {"role": "user", "content": user_message}
        ],
        "max_tokens": 150,
        "temperature": 0.7
    }
    
    # Hacer llamada a API
    response = requests.post(url, json=data, headers=headers)
    
    # Verificar si hubo error
    if response.status_code != 200:
        return f"Error: {response.status_code} - {response.text}"
    
    # Extraer mensaje del bot
    result = response.json()
    bot_message = result["choices"][0]["message"]["content"]
    
    return bot_message

# Programa principal
if __name__ == "__main__":
    print("=" * 60)
    print("🤖 CHATBOT CON AZURE OPENAI")
    print("=" * 60)
    print("Escribe 'salir' para terminar\n")
    
    while True:
        # Pedir input del usuario
        user_input = input("👤 Tú: ")
        
        # Salir si escribe 'salir'
        if user_input.lower() in ['salir', 'exit', 'quit']:
            print("\n👋 ¡Hasta luego!")
            break
        
        # Ignorar mensajes vacíos
        if not user_input.strip():
            continue
        
        # Obtener respuesta del bot
        bot_response = chat(user_input)
        
        # Mostrar respuesta
        print(f"\n🤖 Bot: {bot_response}\n")