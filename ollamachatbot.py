import ollama
import requests
import datetime
import csv
import os

def guardar_en_log(ubicacion_exacta, temperatura, estado, pregunta):
    archivo_csv = 'registro_consultas_clima.csv'
    fecha_exacta = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    nuevo_archivo = not os.path.exists(archivo_csv)
    
    with open(archivo_csv, mode='a', newline='', encoding='utf-8') as f:
        escritor = csv.writer(f)
        if nuevo_archivo:
            escritor.writerow(['Fecha y Hora', 'Ubicacion Real', 'Temperatura (C)', 'Estado', 'Pregunta Usuario'])
        escritor.writerow([fecha_exacta, ubicacion_exacta, temperatura, estado, pregunta])

def obtener_coordenadas(ciudad):
    # Pedimos más detalles a la API (país y región)
    url_geo = f"https://geocoding-api.open-meteo.com/v1/search?name={ciudad}&count=1&language=es&format=json"
    try:
        res = requests.get(url_geo, timeout=10).json()
        if 'results' in res:
            resultado = res['results'][0]
            lat = resultado['latitude']
            lon = resultado['longitude']
            
            # Construimos un nombre ultra-preciso
            nombre = resultado.get('name', '')
            region = resultado.get('admin1', '')
            pais = resultado.get('country', '')
            ubicacion_full = f"{nombre} ({region}, {pais})"
            
            return lat, lon, ubicacion_full
    except:
        pass
    return None, None, None

def obtener_clima_real(ciudad_buscada, pregunta_original):
    lat, lon, ubicacion_full = obtener_coordenadas(ciudad_buscada)
    
    if lat is None:
        return f"No he podido localizar '{ciudad_buscada}' en el mapa global."

    url_clima = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,weather_code&timezone=auto"
    
    try:
        print(f"📡 Geolocalizando: {ubicacion_full}...")
        res = requests.get(url_clima, timeout=10).json()
        temp = res['current']['temperature_2m']
        code = res['current']['weather_code']
        
        estados = {0: "Despejado", 1: "Casi despejado", 2: "Parcialmente nublado", 3: "Nublado", 45: "Niebla", 51: "Llovizna", 61: "Lluvia", 71: "Nieve", 95: "Tormenta"}
        estado = estados.get(code, "Variable")
        
        # Guardamos la ubicación completa en el log
        guardar_en_log(ubicacion_full, temp, estado, pregunta_original)
        
        return f"El clima real en {ubicacion_full} es de {temp}°C y está {estado}."
    except:
        return "Error al conectar con la estación meteorológica."

def iniciar_chat():
    modelo = "gemma3:4b"
    historial = [{'role': 'system', 'content': 'Eres un experto consultor de viajes. Usa la ubicación exacta y el clima real proporcionado para dar consejos específicos.'}]

    print(f"\n==========================================")
    print(f" Chatbot Meteorológico de Alta Precisión")
    print(f"==========================================\n")

    while True:
        usuario = input("Tú: ")
        if usuario.lower() in ["salir", "exit"]: break

        # Lógica simple de detección de ciudad
        ciudad_detectada = "Madrid"
        palabras = usuario.lower().split()
        if "en" in palabras:
            idx = palabras.index("en")
            if idx + 1 < len(palabras):
                ciudad_detectada = palabras[idx+1].replace("?", "").capitalize()

        datos_clima = obtener_clima_real(ciudad_detectada, usuario)
        print(f"✅ {datos_clima}")

        fecha_hoy = datetime.datetime.now().strftime("%d/%m/%Y")
        contexto = f"\n[INFO SISTEMA: Hoy {fecha_hoy}. {datos_clima}]"
        
        historial.append({'role': 'user', 'content': usuario + contexto})

        print("🤖 Bot pensando... ", end="", flush=True)
        stream = ollama.chat(model=modelo, messages=historial, stream=True)
        
        print("\rBot: ", end="")
        respuesta_completa = ""
        for parte in stream:
            contenido = parte['message']['content']
            print(contenido, end="", flush=True)
            respuesta_completa += contenido
        
        historial.append({'role': 'assistant', 'content': respuesta_completa})
        print("\n")

if __name__ == "__main__":
    iniciar_chat()