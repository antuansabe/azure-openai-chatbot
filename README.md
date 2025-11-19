# 🤖 Chatbot Inteligente con Azure OpenAI

Chatbot conversacional avanzado desarrollado con Azure OpenAI Service (GPT-4o-mini) que demuestra implementación de IA generativa con múltiples personalidades y memoria contextual.

## 📋 Descripción

Este proyecto implementa un chatbot profesional utilizando Azure OpenAI Service mediante REST API. Incluye características avanzadas como memoria conversacional, múltiples personalidades intercambiables y manejo eficiente de tokens.

**Características principales:**
- ✅ Integración con Azure OpenAI Service (GPT-4o-mini)
- ✅ Memoria conversacional completa
- ✅ 3 personalidades intercambiables (Profesional, Técnico, Casual)
- ✅ Sistema de comandos interactivo
- ✅ Implementación con REST API (sin dependencias complejas)
- ✅ Manejo seguro de credenciales

## 🛠️ Tecnologías

- **Python 3.12**
- **Azure OpenAI Service** (GPT-4o-mini)
- **REST API** con `requests`
- **python-dotenv** para gestión de credenciales

## 📂 Estructura del Proyecto
```
azure-openai-chatbot/
├── chatbot.py                    # Chatbot básico
├── chatbot_con_memoria.py        # Versión con memoria conversacional
├── chatbot_personalidades.py    # Versión completa con personalidades
├── test_env.py                   # Script de verificación de credenciales
├── .env                          # Credenciales (NO incluido en repo)
├── .gitignore                    # Archivos a ignorar
├── requirements.txt              # Dependencias del proyecto
└── README.md                     # Este archivo
```

## 🚀 Instalación

### Prerrequisitos

- Python 3.11+ instalado
- Cuenta de Azure con acceso a Azure OpenAI Service
- Recurso de Azure OpenAI creado con deployment de gpt-4o-mini

### Pasos de instalación

1. **Clonar el repositorio:**
```bash
git clone https://github.com/antuansabe/azure-openai-chatbot.git
cd azure-openai-chatbot
```

2. **Crear entorno virtual:**
```bash
python3 -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. **Instalar dependencias:**
```bash
pip install -r requirements.txt
```

4. **Configurar credenciales:**

Crea un archivo `.env` en la raíz del proyecto:
```env
AZURE_OPENAI_ENDPOINT=tu_endpoint_aqui
AZURE_OPENAI_KEY=tu_key_aqui
AZURE_OPENAI_DEPLOYMENT=gpt-4o-mini
AZURE_OPENAI_API_VERSION=2024-08-01-preview
```

**Obtener credenciales:**
- Ve a [Azure Portal](https://portal.azure.com)
- Navega a tu recurso de Azure OpenAI
- En "Keys and Endpoint", copia el endpoint y una de las keys

## 💻 Uso

### Chatbot Básico
```bash
python chatbot.py
```

Chatbot simple con respuestas directas.

### Chatbot con Memoria
```bash
python chatbot_con_memoria.py
```

El bot recuerda toda la conversación anterior.

**Comandos especiales:**
- `historial` - Ver historial de conversación
- `salir` - Terminar programa

### Chatbot con Personalidades (Recomendado)
```bash
python chatbot_personalidades.py
```

Versión completa con 3 modos de personalidad.

**Personalidades disponibles:**
1. 💼 **Asistente Profesional** - Formal y estructurado
2. 🔬 **Experto Técnico** - Detallado y técnico  
3. 😊 **Amigo Casual** - Relajado y divertido

**Comandos:**
- `/modo [1-3]` - Cambiar personalidad
- `/menu` - Ver personalidades disponibles
- `/historial` - Ver conversación completa
- `/ayuda` - Mostrar ayuda
- `salir` - Terminar programa

## 📸 Capturas de Pantalla

### Modo Profesional
![Profesional](https://via.placeholder.com/600x200?text=Modo+Profesional)

### Modo Técnico
![Técnico](https://via.placeholder.com/600x200?text=Modo+Técnico)

### Modo Casual
![Casual](https://via.placeholder.com/600x200?text=Modo+Casual)

## 🎯 Casos de Uso

- **Asistente Virtual Empresarial**: Atención al cliente 24/7
- **Tutor Educativo**: Explicaciones técnicas personalizadas
- **Compañero de Aprendizaje**: Práctica conversacional
- **Prototipo de Producto**: Base para chatbots especializados

## 🔒 Seguridad

- ✅ Credenciales en archivo `.env` (no versionado)
- ✅ `.gitignore` configurado correctamente
- ✅ API Keys nunca expuestas en código
- ✅ Gestión segura de tokens

## 💰 Costos

**Azure OpenAI - GPT-4o-mini:**
- ~$0.15 USD por millón de tokens
- Proyecto completo (pruebas): ~$0.01 - $0.05 USD
- Pay-as-you-go (sin costo fijo mensual)

## 📚 Aprendizajes Clave

Este proyecto demuestra:
- Integración con servicios cloud de Azure
- Implementación de APIs REST
- Manejo de estado conversacional
- Arquitectura de sistemas de IA
- Prompt engineering efectivo
- Gestión segura de credenciales

## 🔄 Próximas Mejoras

- [ ] Interfaz web con Flask/FastAPI
- [ ] Guardar conversaciones en base de datos
- [ ] Análisis de sentimiento de mensajes
- [ ] Streaming de respuestas
- [ ] Límites de tokens configurables
- [ ] Integración con Speech-to-Text

## 👤 Autor

**Antonio Fernández**
- Email: antuansabe@gmail.com
- GitHub: [@antuansabe](https://github.com/antuansabe)
- LinkedIn: [Tu LinkedIn]

## 📄 Licencia

Este proyecto es de código abierto y está disponible bajo la [Licencia MIT](LICENSE).

## 🙏 Agradecimientos

- Microsoft Azure por la plataforma Azure OpenAI
- OpenAI por los modelos GPT
- Comunidad de desarrolladores de IA

---

⭐ Si este proyecto te fue útil, ¡déjame una estrella en GitHub!
