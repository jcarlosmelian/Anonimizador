"""
Servidor de Anonimización con Ollama
Proyecto: Alegaciones Ley de Turismo de Canarias - Cumplimiento RGPD
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import json
import re
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Permitir peticiones desde el navegador

# Configuración de Ollama
OLLAMA_URL = "http://localhost:11434/api/generate"
MODELO = "llama3.2:3b"  # Puede cambiar a mistral, phi3, etc.

def generar_codigo_unico(tipo, codigos_usados):
    """Genera un código único para anonimización"""
    prefijos = {
        'PERSONA': 'PER',
        'DNI': 'DNI',
        'EMAIL': 'EML',
        'TELEFONO': 'TEL',
        'DIRECCION': 'DIR',
        'IBAN': 'BAN'
    }
    
    prefijo = prefijos.get(tipo, 'GEN')
    contador = 1
    
    while True:
        codigo = f"{prefijo}_{contador:04d}"
        if codigo not in codigos_usados:
            codigos_usados.add(codigo)
            return codigo
        contador += 1

def consultar_ollama(texto, prompt_sistema):
    """Consulta al modelo Ollama local"""
    payload = {
        "model": MODELO,
        "prompt": prompt_sistema + "\n\nTEXTO A ANALIZAR:\n" + texto,
        "stream": False,
        "temperature": 0.1  # Baja temperatura para respuestas consistentes
    }
    
    try:
        respuesta = requests.post(OLLAMA_URL, json=payload, timeout=120)
        if respuesta.status_code == 200:
            return respuesta.json()['response']
        else:
            return None
    except Exception as e:
        print(f"Error al consultar Ollama: {str(e)}")
        return None

def extraer_json_de_respuesta(texto_respuesta):
    """Extrae el JSON de la respuesta del modelo, incluso si viene con texto adicional"""
    try:
        # Buscar JSON entre ```json y ``` o directamente
        patron_json = r'```json\s*(.*?)\s*```'
        match = re.search(patron_json, texto_respuesta, re.DOTALL)
        
        if match:
            json_str = match.group(1)
        else:
            # Intentar extraer cualquier estructura JSON
            match = re.search(r'\{.*\}', texto_respuesta, re.DOTALL)
            if match:
                json_str = match.group(0)
            else:
                json_str = texto_respuesta
        
        return json.loads(json_str)
    except:
        # Si falla, intentar parsear directamente
        try:
            return json.loads(texto_respuesta)
        except:
            return {"entidades": []}

@app.route('/procesar', methods=['POST'])
def procesar_documento():
    """Endpoint principal para procesar documentos"""
    data = request.json
    texto_original = data.get('texto', '')
    opciones = data.get('opciones', {})
    
    if not texto_original:
        return jsonify({"error": "No se proporcionó texto"}), 400
    
    # Construir prompt específico según las opciones seleccionadas
    tipos_detectar = []
    if opciones.get('detectNames', True):
        tipos_detectar.append("nombres completos de personas (con o sin tratamiento como D., Doña, Sr., etc.)")
    if opciones.get('detectDNI', True):
        tipos_detectar.append("números de DNI y NIE españoles (formato: 8 dígitos + letra o X/Y/Z + 7 dígitos + letra)")
    if opciones.get('detectEmail', True):
        tipos_detectar.append("direcciones de correo electrónico")
    if opciones.get('detectPhone', True):
        tipos_detectar.append("números de teléfono españoles (fijos y móviles)")
    if opciones.get('detectAddress', True):
        tipos_detectar.append("direcciones postales completas")
    
    tipos_str = ", ".join(tipos_detectar)
    
    prompt_sistema = f"""Eres un sistema experto en detección de datos personales para cumplimiento del RGPD en documentos legales españoles.

Tu tarea es identificar y extraer ÚNICAMENTE los siguientes tipos de datos personales del texto: {tipos_str}.

INSTRUCCIONES CRÍTICAS:
1. Debes responder ÚNICAMENTE con un objeto JSON válido, sin texto adicional antes ni después
2. NO incluyas explicaciones, comentarios ni texto fuera del JSON
3. El JSON debe tener exactamente esta estructura:

{{
  "entidades": [
    {{
      "tipo": "PERSONA|DNI|EMAIL|TELEFONO|DIRECCION|IBAN",
      "valor": "texto exacto encontrado",
      "contexto": "frase donde aparece (máximo 50 caracteres)"
    }}
  ]
}}

REGLAS DE DETECCIÓN:
- PERSONA: Nombres completos con tratamiento (D., Doña, Sr., Fdo.) o apellidos múltiples con mayúscula inicial
- DNI: Formato 12345678Z o X1234567Z (valida letra si es posible)
- EMAIL: Formato completo usuario@dominio.extension
- TELEFONO: Números españoles (+34, 6XX, 7XX, 8XX, 9XX con 9 dígitos)
- DIRECCION: Calles, avenidas, plazas con número y/o código postal
- IBAN: Cuentas bancarias formato ES seguido de dígitos

NO DETECTES:
- Nombres de lugares, ciudades, regiones (Canarias, Las Palmas, etc.)
- Nombres de instituciones (Gobierno, Cabildo, Ayuntamiento, etc.)
- Nombres de leyes o normativas
- Fechas solas sin otros datos
- Cargos o títulos sin nombre personal

RESPONDE SOLO EL JSON, NADA MÁS."""

    # Consultar a Ollama
    print(f"Consultando a Ollama con modelo {MODELO}...")
    respuesta_llm = consultar_ollama(texto_original, prompt_sistema)
    
    if not respuesta_llm:
        return jsonify({"error": "Error al comunicarse con Ollama"}), 500
    
    print("Respuesta de Ollama recibida")
    print(f"Respuesta: {respuesta_llm[:500]}...")  # Primeros 500 caracteres para debug
    
    # Extraer JSON de la respuesta
    datos_extraidos = extraer_json_de_respuesta(respuesta_llm)
    entidades = datos_extraidos.get('entidades', [])
    
    # Generar códigos únicos y tabla de correspondencias
    codigos_usados = set()
    correspondencias = {}
    texto_anonimizado = texto_original
    
    # Ordenar entidades por posición en el texto (de atrás hacia adelante para mantener índices)
    entidades_con_posicion = []
    for entidad in entidades:
        valor = entidad['valor']
        # Buscar todas las ocurrencias
        for match in re.finditer(re.escape(valor), texto_original):
            entidades_con_posicion.append({
                'tipo': entidad['tipo'],
                'valor': valor,
                'contexto': entidad.get('contexto', ''),
                'inicio': match.start(),
                'fin': match.end()
            })
    
    # Ordenar de mayor a menor posición
    entidades_con_posicion.sort(key=lambda x: x['inicio'], reverse=True)
    
    # Procesar reemplazos
    stats = {
        'total': 0,
        'nombres': 0,
        'dni': 0,
        'emails': 0,
        'telefonos': 0,
        'direcciones': 0,
        'iban': 0
    }
    
    for entidad in entidades_con_posicion:
        valor = entidad['valor']
        tipo = entidad['tipo']
        
        # Verificar si ya existe código para este valor
        codigo_existente = None
        for cod, info in correspondencias.items():
            if info['valor_original'] == valor and info['tipo'] == tipo:
                codigo_existente = cod
                break
        
        if not codigo_existente:
            # Generar nuevo código
            codigo = generar_codigo_unico(tipo, codigos_usados)
            correspondencias[codigo] = {
                'tipo': tipo,
                'valor_original': valor,
                'contexto': entidad['contexto'],
                'timestamp': datetime.now().isoformat()
            }
            
            # Actualizar estadísticas
            stats['total'] += 1
            if tipo == 'PERSONA':
                stats['nombres'] += 1
            elif tipo == 'DNI':
                stats['dni'] += 1
            elif tipo == 'EMAIL':
                stats['emails'] += 1
            elif tipo == 'TELEFONO':
                stats['telefonos'] += 1
            elif tipo == 'DIRECCION':
                stats['direcciones'] += 1
            elif tipo == 'IBAN':
                stats['iban'] += 1
        else:
            codigo = codigo_existente
        
        # Reemplazar en el texto
        texto_anonimizado = (
            texto_anonimizado[:entidad['inicio']] +
            f"[{codigo}]" +
            texto_anonimizado[entidad['fin']:]
        )
    
    return jsonify({
        'texto_anonimizado': texto_anonimizado,
        'correspondencias': correspondencias,
        'estadisticas': stats,
        'modelo_usado': MODELO
    })

@app.route('/estado', methods=['GET'])
def verificar_estado():
    """Verifica que Ollama esté funcionando"""
    try:
        respuesta = requests.get("http://localhost:11434/api/tags", timeout=5)
        if respuesta.status_code == 200:
            modelos = respuesta.json().get('models', [])
            return jsonify({
                'estado': 'ok',
                'ollama_activo': True,
                'modelos_disponibles': [m['name'] for m in modelos]
            })
        else:
            return jsonify({
                'estado': 'error',
                'ollama_activo': False,
                'mensaje': 'Ollama no responde correctamente'
            })
    except:
        return jsonify({
            'estado': 'error',
            'ollama_activo': False,
            'mensaje': 'No se puede conectar con Ollama. Asegúrese de que esté ejecutándose.'
        })

@app.route('/cambiar_modelo', methods=['POST'])
def cambiar_modelo():
    """Permite cambiar el modelo de Ollama a usar"""
    global MODELO
    data = request.json
    nuevo_modelo = data.get('modelo', '')
    
    if nuevo_modelo:
        MODELO = nuevo_modelo
        return jsonify({
            'estado': 'ok',
            'modelo_actual': MODELO
        })
    else:
        return jsonify({
            'estado': 'error',
            'mensaje': 'No se especificó modelo'
        }), 400

if __name__ == '__main__':
    print("=" * 60)
    print("SERVIDOR DE ANONIMIZACIÓN CON OLLAMA")
    print("Proyecto: Alegaciones Ley de Turismo de Canarias")
    print("=" * 60)
    print(f"\nModelo configurado: {MODELO}")
    print("\nVerificando conexión con Ollama...")
    
    try:
        respuesta = requests.get("http://localhost:11434/api/tags", timeout=5)
        if respuesta.status_code == 200:
            print("✓ Ollama está funcionando correctamente")
            modelos = respuesta.json().get('models', [])
            if modelos:
                print(f"\nModelos disponibles: {', '.join([m['name'] for m in modelos])}")
            else:
                print("\n⚠ No hay modelos descargados en Ollama")
                print("Ejecute: ollama pull llama3.2:3b")
        else:
            print("✗ Ollama no responde correctamente")
    except:
        print("✗ No se puede conectar con Ollama")
        print("\nAsegúrese de que Ollama esté ejecutándose:")
        print("  Windows/Mac: Abra la aplicación Ollama")
        print("  Linux: ejecute 'ollama serve' en otra terminal")
    
    print("\n" + "=" * 60)
    print("Servidor iniciándose en http://localhost:8000")
    print("=" * 60)
    print("\nPresione Ctrl+C para detener el servidor\n")
    
    app.run(host='0.0.0.0', port=8000, debug=True)
