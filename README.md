# 🌦️ AI Weather Agent: RAG-based Local Chatbot

Este proyecto es un asistente meteorológico inteligente desarrollado en **Python** que utiliza un modelo de lenguaje de gran escala (LLM) local (**Gemma 3:4b** via Ollama) y técnicas de **RAG (Retrieval-Augmented Generation)** para proporcionar consejos de viaje basados en datos climáticos en tiempo real.

## 🚀 Características Clave

* **IA Local:** Utiliza el modelo Gemma 3 (3.3GB) ejecutándose localmente para máxima privacidad y latencia reducida.
* **RAG en Tiempo Real:** El sistema no alucina; consulta la API de **Open-Meteo** para obtener datos climáticos exactos antes de generar una respuesta.
* **Geolocalización Global:** Integración con la API de Geocoding para identificar coordenadas, regiones y países de forma precisa.
* **Pipeline de Datos (CSV Log):** Todas las consultas, ubicaciones detectadas y datos técnicos se almacenan automáticamente en un archivo `registro_consultas_clima.csv` para su posterior análisis.

## 🛠️ Stack Tecnológico

* **Lenguaje:** Python 3.10+
* **LLM Orquestador:** [Ollama](https://ollama.ai/) (Modelo: `gemma3:4b`)
* **APIs Externas:** Open-Meteo (Weather & Geocoding)
* **Librerías Python:** `requests`, `datetime`, `csv`, `os`

## 📊 Ejemplo de Funcionamiento

Cuando un usuario pregunta: *"¿Qué ropa necesito para Moscú?"*, el sistema realiza el siguiente pipeline:
1. **Geolocalización:** Traduce "Moscú" a `(55.75, 37.61)`.
2. **Extracción:** Consulta el clima actual (ej. `-6.4°C, Nublado`).
3. **Inyección de Contexto:** Envía al LLM los datos reales junto a la pregunta del usuario.
4. **Respuesta Inteligente:** El LLM razona que se necesita ropa térmica y calzado para nieve.
5. **Persistencia:** Guarda la transacción en el dataset local.

## ⚙️ Instalación y Uso

1. **Instalar Ollama** y descargar el modelo:
   ```bash
   ollama run gemma3:4b