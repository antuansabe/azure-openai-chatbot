"""
Chatbot con Azure OpenAI - Versión con Memoria Conversacional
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

# Construir URL
url = f"{ENDPOINT}/openai/deployments/{DEPLOYMENT}/chat/completions?api-version={API_VERSION}"

# Headers
headers = {
    "Content-Type": "application/json",
    "api-key": API_KEY
}

# Historial de conversación (MEMORIA)
conversation_history = [
    {"role": "system", "content": "Eres un asistente útil y amigable. Recuerdas el contexto de la conversación."}
]

def chat_with_memory(user_message):
    """Envía mensaje con historial completo"""
    
    # Agregar mensaje del usuario al historial
    conversation_history.append({"role": "user", "content": user_message})
    
    # Preparar datos con TODO el historial
    data = {
        "messages": conversation_history,  # ← TODA la conversación
        "max_tokens": 200,
        "temperature": 0.7
    }
    
    # Llamada a API
    response = requests.post(url, json=data, headers=headers)
    
    if response.status_code != 200:
        return f"Error: {response.status_code} - {response.text}"
    
    # Extraer respuesta
    result = response.json()
    bot_message = result["choices"][0]["message"]["content"]
    
    # Agregar respuesta del bot al historial
    conversation_history.append({"role": "assistant", "content": bot_message})
    
    return bot_message

# Programa principal
if __name__ == "__main__":
    print("=" * 60)
    print("🤖 CHATBOT CON MEMORIA - AZURE OPENAI")
    print("=" * 60)
    print("El bot recordará toda la conversación")
    print("Escribe 'salir' para terminar")
    print("Escribe 'historial' para ver la memoria\n")
    
    while True:
        user_input = input("👤 Tú: ")
        
        if user_input.lower() in ['salir', 'exit', 'quit']:
            print("\n👋 ¡Hasta luego!")
            break
        
        # Comando especial para ver historial
        if user_input.lower() == 'historial':
            print("\n📜 HISTORIAL DE CONVERSACIÓN:")
            for i, msg in enumerate(conversation_history):
                role = "🤖 Sistema" if msg["role"] == "system" else ("👤 Tú" if msg["role"] == "user" else "🤖 Bot")
                print(f"{i}. {role}: {msg['content'][:50]}...")
            print()
            continue
        
        if not user_input.strip():
            continue
        
        # Obtener respuesta con memoria
        bot_response = chat_with_memory(user_input)
        print(f"\n🤖 Bot: {bot_response}\n")
