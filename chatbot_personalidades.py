"""
Chatbot con Azure OpenAI - Versión con Múltiples Personalidades
Proyecto 3 - Portfolio Azure AI
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()

# Configuración Azure OpenAI
ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
API_KEY = os.getenv("AZURE_OPENAI_KEY")
DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")
API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION")

url = f"{ENDPOINT}/openai/deployments/{DEPLOYMENT}/chat/completions?api-version={API_VERSION}"

headers = {
    "Content-Type": "application/json",
    "api-key": API_KEY
}

# PERSONALIDADES DISPONIBLES
PERSONALIDADES = {
    "1": {
        "nombre": "Asistente Profesional",
        "emoji": "💼",
        "system_prompt": "Eres un asistente profesional y formal. Respondes de manera educada, precisa y estructurada. Usas lenguaje corporativo apropiado."
    },
    "2": {
        "nombre": "Experto Técnico",
        "emoji": "🔬",
        "system_prompt": "Eres un experto técnico en tecnología e IA. Proporcionas explicaciones detalladas, usas terminología técnica correcta y ofreces ejemplos concretos."
    },
    "3": {
        "nombre": "Amigo Casual",
        "emoji": "😊",
        "system_prompt": "Eres un amigo casual y divertido. Usas lenguaje relajado, emojis ocasionales, y haces las conversaciones amenas. Eres cercano pero respetuoso."
    }
}

# Estado actual
personalidad_actual = "1"
conversation_history = []

def inicializar_conversacion():
    """Inicializa o reinicia la conversación con la personalidad actual"""
    global conversation_history
    conversation_history = [
        {"role": "system", "content": PERSONALIDADES[personalidad_actual]["system_prompt"]}
    ]

def cambiar_personalidad(numero):
    """Cambia la personalidad del bot"""
    global personalidad_actual
    if numero in PERSONALIDADES:
        personalidad_actual = numero
        inicializar_conversacion()
        return True
    return False

def chat(user_message):
    """Envía mensaje con historial"""
    conversation_history.append({"role": "user", "content": user_message})
    
    data = {
        "messages": conversation_history,
        "max_tokens": 250,
        "temperature": 0.7
    }
    
    response = requests.post(url, json=data, headers=headers)
    
    if response.status_code != 200:
        return f"Error: {response.status_code}"
    
    result = response.json()
    bot_message = result["choices"][0]["message"]["content"]
    
    conversation_history.append({"role": "assistant", "content": bot_message})
    
    return bot_message

def mostrar_menu():
    """Muestra menú de personalidades"""
    print("\n" + "=" * 60)
    print("🎭 PERSONALIDADES DISPONIBLES:")
    print("=" * 60)
    for key, persona in PERSONALIDADES.items():
        marca = "✓" if key == personalidad_actual else " "
        print(f"  [{marca}] {key}. {persona['emoji']} {persona['nombre']}")
    print("=" * 60)
    print(f"\n🤖 Modo actual: {PERSONALIDADES[personalidad_actual]['emoji']} {PERSONALIDADES[personalidad_actual]['nombre']}\n")

def mostrar_ayuda():
    """Muestra comandos disponibles"""
    print("\n📋 COMANDOS ESPECIALES:")
    print("  /modo [1-3]  - Cambiar personalidad")
    print("  /menu        - Ver personalidades disponibles")
    print("  /historial   - Ver conversación completa")
    print("  /ayuda       - Mostrar esta ayuda")
    print("  salir        - Terminar programa\n")

# Programa principal
if __name__ == "__main__":
    print("=" * 60)
    print("🤖 CHATBOT CON PERSONALIDADES - AZURE OPENAI")
    print("=" * 60)
    
    inicializar_conversacion()
    mostrar_menu()
    mostrar_ayuda()
    
    while True:
        user_input = input("👤 Tú: ")
        
        # Comando salir
        if user_input.lower() in ['salir', 'exit', 'quit']:
            print("\n👋 ¡Hasta luego!")
            break
        
        # Comando cambiar modo
        if user_input.lower().startswith('/modo'):
            try:
                numero = user_input.split()[1]
                if cambiar_personalidad(numero):
                    print(f"\n✅ Cambiado a: {PERSONALIDADES[personalidad_actual]['emoji']} {PERSONALIDADES[personalidad_actual]['nombre']}")
                    print("⚠️  Conversación reiniciada con nueva personalidad\n")
                else:
                    print("\n❌ Personalidad inválida. Usa /modo 1, /modo 2, o /modo 3\n")
            except:
                print("\n❌ Uso: /modo [1-3]\n")
            continue
        
        # Comando mostrar menú
        if user_input.lower() == '/menu':
            mostrar_menu()
            continue
        
        # Comando mostrar historial
        if user_input.lower() == '/historial':
            print("\n📜 HISTORIAL DE CONVERSACIÓN:")
            for i, msg in enumerate(conversation_history):
                if msg["role"] == "system":
                    continue
                role = "👤 Tú" if msg["role"] == "user" else "🤖 Bot"
                print(f"{i}. {role}: {msg['content'][:80]}...")
            print()
            continue
        
        # Comando ayuda
        if user_input.lower() == '/ayuda':
            mostrar_ayuda()
            continue
        
        # Ignorar mensajes vacíos
        if not user_input.strip():
            continue
        
        # Procesar mensaje normal
        bot_response = chat(user_input)
        print(f"\n🤖 Bot: {bot_response}\n")
