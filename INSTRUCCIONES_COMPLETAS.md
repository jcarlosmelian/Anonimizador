# GUÍA COMPLETA DE INSTALACIÓN Y USO
## Sistema de Anonimización con Inteligencia Artificial
### Proyecto: Alegaciones Ley de Turismo de Canarias

---

## 📋 ÍNDICE
1. Requisitos del Sistema
2. Instalación Paso a Paso
3. Primer Uso
4. Uso Diario del Sistema
5. Solución de Problemas
6. Preguntas Frecuentes

---

## 1️⃣ REQUISITOS DEL SISTEMA

Antes de comenzar, asegúrese de que su ordenador cumple con estos requisitos:

- **Sistema Operativo**: Windows 10/11, macOS 10.15 o superior, o Linux
- **Memoria RAM**: Mínimo 8 GB (recomendado 16 GB)
- **Espacio en disco**: Al menos 10 GB libres
- **Conexión a internet**: Solo para la instalación inicial
- **Procesador**: Intel i5 o equivalente (generación 8 o superior)

---

## 2️⃣ INSTALACIÓN PASO A PASO

### PASO 1: Instalar Ollama

Ollama es el programa que ejecuta la inteligencia artificial en su ordenador.

#### Para Windows:

1. Abra su navegador web (Chrome, Edge, Firefox)
2. Vaya a: **https://ollama.com/download**
3. Haga clic en el botón "Download for Windows"
4. Espere a que se descargue el archivo (se llamará algo como "OllamaSetup.exe")
5. Busque el archivo descargado (normalmente en la carpeta "Descargas")
6. Haga doble clic en el archivo para instalarlo
7. Siga las instrucciones en pantalla:
   - Haga clic en "Siguiente" o "Next"
   - Acepte los términos y condiciones
   - Haga clic en "Instalar" o "Install"
8. Espere a que termine la instalación (puede tardar 2-3 minutos)
9. Haga clic en "Finalizar" o "Finish"

**IMPORTANTE**: Después de instalar, Ollama debería iniciarse automáticamente. Verá un icono pequeño en la barra de tareas (abajo a la derecha, junto al reloj). Si no lo ve, busque "Ollama" en el menú Inicio y ábralo.

#### Para macOS:

1. Abra su navegador web (Safari, Chrome, Firefox)
2. Vaya a: **https://ollama.com/download**
3. Haga clic en el botón "Download for Mac"
4. Espere a que se descargue el archivo (se llamará "Ollama.dmg")
5. Busque el archivo descargado y haga doble clic
6. Arrastre el icono de Ollama a la carpeta "Aplicaciones"
7. Abra "Aplicaciones" y haga doble clic en "Ollama"
8. Si aparece un mensaje de seguridad, haga clic en "Abrir"

Ollama ahora estará ejecutándose. Verá un icono en la barra de menú superior.

#### Para Linux:

Abra una terminal y ejecute:
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### PASO 2: Descargar el Modelo de Inteligencia Artificial

Una vez Ollama esté instalado y ejecutándose, debe descargar el modelo de IA.

#### Para Windows:

1. Presione la tecla **Windows + R** en su teclado
2. Escriba: `cmd` y presione Enter
3. Se abrirá una ventana negra (la "Consola de Comandos")
4. Escriba exactamente esto (o cópielo y péguelo):
   ```
   ollama pull llama3.2:3b
   ```
5. Presione Enter
6. Espere a que se descargue (puede tardar 5-15 minutos dependiendo de su conexión)
7. Verá una barra de progreso mostrando la descarga
8. Cuando termine, verá un mensaje indicando que se completó
9. Puede cerrar la ventana negra

#### Para macOS:

1. Abra "Terminal" (búsquelo en Spotlight presionando Cmd + Espacio y escribiendo "Terminal")
2. Escriba exactamente esto:
   ```
   ollama pull llama3.2:3b
   ```
3. Presione Enter
4. Espere a que se descargue (5-15 minutos)
5. Cuando termine, puede cerrar la Terminal

#### Para Linux:

Abra una terminal y ejecute:
```bash
ollama pull llama3.2:3b
```

**NOTA**: El modelo llama3.2:3b pesa aproximadamente 2 GB. Asegúrese de tener una buena conexión a internet.

### PASO 3: Instalar Python

Python es el lenguaje de programación que necesitamos para que el servidor funcione.

#### Para Windows:

1. Vaya a: **https://www.python.org/downloads/**
2. Haga clic en el botón amarillo "Download Python 3.x.x"
3. Espere a que se descargue
4. Busque el archivo descargado y haga doble clic
5. **MUY IMPORTANTE**: En la primera pantalla, marque la casilla que dice "Add Python to PATH"
6. Haga clic en "Install Now"
7. Espere a que termine la instalación
8. Haga clic en "Close"

#### Para macOS:

1. Vaya a: **https://www.python.org/downloads/**
2. Descargue e instale Python siguiendo las instrucciones

O use Homebrew si lo tiene instalado:
```bash
brew install python
```

#### Para Linux:

Python generalmente ya está instalado. Verifique ejecutando:
```bash
python3 --version
```

Si no está instalado:
```bash
sudo apt-get update
sudo apt-get install python3 python3-pip
```

### PASO 4: Instalar las Dependencias de Python

Necesitamos instalar algunos componentes adicionales para Python.

#### Para Windows:

1. Presione **Windows + R**
2. Escriba: `cmd` y presione Enter
3. En la ventana negra que se abre, escriba:
   ```
   pip install flask flask-cors requests
   ```
4. Presione Enter
5. Espere a que se instalen (30-60 segundos)
6. Verá varios mensajes pasando por la pantalla
7. Cuando vea de nuevo el cursor parpadeando, ha terminado
8. Puede cerrar la ventana

#### Para macOS/Linux:

Abra Terminal y ejecute:
```bash
pip3 install flask flask-cors requests
```

### PASO 5: Preparar los Archivos del Sistema

1. Cree una carpeta en su escritorio llamada "Anonimizador"
2. Descargue los dos archivos que le he proporcionado:
   - `servidor_ollama.py`
   - `anonimizador_ollama.html`
3. Coloque ambos archivos en la carpeta "Anonimizador"

---

## 3️⃣ PRIMER USO

### Iniciar el Sistema por Primera Vez

1. **Verificar que Ollama esté ejecutándose:**
   - Windows: Busque el icono de Ollama en la barra de tareas (abajo a la derecha)
   - Mac: Busque el icono en la barra de menú superior
   - Si no está ejecutándose, busque "Ollama" en el menú de aplicaciones y ábralo

2. **Iniciar el Servidor:**
   
   #### Para Windows:
   - Vaya a la carpeta "Anonimizador" que creó
   - Mantenga presionada la tecla **Shift** y haga clic derecho en un espacio vacío de la carpeta
   - Seleccione "Abrir ventana de PowerShell aquí" o "Abrir ventana de comandos aquí"
   - Escriba:
     ```
     python servidor_ollama.py
     ```
   - Presione Enter
   
   #### Para macOS/Linux:
   - Abra Terminal
   - Navegue a la carpeta (use `cd` seguido de la ruta):
     ```
     cd ~/Desktop/Anonimizador
     ```
   - Ejecute:
     ```
     python3 servidor_ollama.py
     ```

3. **Verificar que el servidor esté funcionando:**
   - Verá varios mensajes en la ventana
   - Debería ver algo como:
     ```
     ✓ Ollama está funcionando correctamente
     Modelos disponibles: llama3.2:3b
     Servidor iniciándose en http://localhost:5000
     ```
   - **NO CIERRE ESTA VENTANA**. El servidor debe mantenerse ejecutándose.

4. **Abrir la Interfaz Web:**
   - Busque el archivo `anonimizador_ollama.html` en la carpeta
   - Haga doble clic en él
   - Se abrirá en su navegador web predeterminado
   - **ALTERNATIVA**: Haga clic derecho en el archivo, "Abrir con" y seleccione su navegador preferido (Chrome, Firefox, Edge)

5. **Verificar que todo funcione:**
   - En la interfaz web, debe ver badges verdes en la parte superior:
     - "✓ 100% RGPD Compliant"
     - "✓ Ollama Activo"
   - En el panel "Estado del Sistema" debe ver:
     - Servidor Backend: ✓ Conectado
     - Ollama: ✓ Funcionando
     - Modelos Disponibles: 1 disponible(s)
   - Si todo está verde, ¡el sistema está listo!

---

## 4️⃣ USO DIARIO DEL SISTEMA

### Iniciar el Sistema (días siguientes)

Cada vez que quiera usar el sistema:

1. **Asegúrese de que Ollama esté ejecutándose**
   - Busque el icono en su barra de tareas/menú
   - Si no está, abra Ollama desde el menú de aplicaciones

2. **Inicie el servidor**
   - Vaya a la carpeta "Anonimizador"
   - Abra la ventana de comandos/terminal en esa carpeta
   - Ejecute: `python servidor_ollama.py` (Windows) o `python3 servidor_ollama.py` (Mac/Linux)
   - Mantenga esta ventana abierta

3. **Abra la interfaz web**
   - Haga doble clic en `anonimizador_ollama.html`

### Procesar un Documento

1. **Preparar el documento:**
   - Puede pegar el texto directamente en el área "Documento Original"
   - O puede cargar un archivo .txt usando el botón "Cargar Archivo"

2. **Configurar opciones:**
   - Marque qué tipos de datos desea detectar:
     - ✓ Nombres de Personas
     - ✓ DNI/NIE
     - ✓ Correos Electrónicos
     - ✓ Números de Teléfono
     - ✓ Direcciones Postales
   - Por defecto, todas están marcadas

3. **Procesar:**
   - Haga clic en el botón azul "🔄 Procesar con IA"
   - Aparecerá un mensaje "Procesando documento con IA..."
   - **ESPERE**: El procesamiento puede tardar entre 30 y 90 segundos
   - NO cierre la página ni la ventana del servidor durante el procesamiento

4. **Revisar resultados:**
   - El documento anonimizado aparecerá en el panel derecho
   - Los datos personales se reemplazan con códigos como [PER_0001], [DNI_0001], etc.
   - Revise las estadísticas en la parte inferior
   - Consulte la tabla de correspondencias para ver qué códigos corresponden a qué datos

5. **Guardar resultados:**
   - Haga clic en "💾 Descargar Anonimizado" para guardar el documento procesado
   - Haga clic en "📊 Exportar a Excel (CSV)" para guardar la tabla de correspondencias
   - **IMPORTANTE**: La tabla de correspondencias es confidencial. Guárdela en un lugar seguro

### Cerrar el Sistema

Cuando termine de trabajar:

1. Cierre la página web (el navegador)
2. En la ventana del servidor (la ventana negra/terminal):
   - Presione **Ctrl + C** en su teclado
   - El servidor se detendrá
   - Puede cerrar la ventana
3. Opcionalmente, puede cerrar Ollama (aunque puede dejarlo ejecutándose)

---

## 5️⃣ SOLUCIÓN DE PROBLEMAS

### Problema: El badge de Ollama aparece rojo

**Solución:**
1. Verifique que Ollama esté ejecutándose:
   - Busque el icono en la barra de tareas/menú
   - Si no está, abra Ollama desde el menú de aplicaciones
2. Espere 5-10 segundos y la página se actualizará automáticamente
3. Si sigue rojo, cierre y vuelva a abrir Ollama

### Problema: Error "No se puede conectar con el servidor"

**Solución:**
1. Verifique que el servidor esté ejecutándose:
   - Debe tener la ventana de comandos/terminal abierta con `servidor_ollama.py` ejecutándose
2. Si cerró la ventana por error, vuelva a iniciar el servidor
3. Actualice la página web (F5 o Ctrl+R)

### Problema: "No hay modelos instalados"

**Solución:**
1. Abra una ventana de comandos/terminal
2. Ejecute: `ollama pull llama3.2:3b`
3. Espere a que se descargue completamente
4. Reinicie el servidor
5. Actualice la página web

### Problema: El procesamiento es muy lento (más de 2 minutos)

**Posibles soluciones:**
1. Su ordenador puede estar haciendo otras tareas pesadas. Cierre programas innecesarios.
2. El documento puede ser muy largo. Divídalo en secciones más pequeñas.
3. Puede cambiar a un modelo más rápido pero menos preciso:
   - En la ventana de comandos: `ollama pull phi3:mini`
   - Luego selecciónelo en el menú desplegable de la interfaz

### Problema: No detecta algunos datos personales

**Soluciones:**
1. Verifique que las opciones de detección estén marcadas
2. El formato del dato puede ser inusual. Revise manualmente.
3. Pruebe con un modelo más grande para mayor precisión:
   - En la ventana de comandos: `ollama pull mistral:7b`
   - Selecciónelo en la interfaz (será más lento pero más preciso)

### Problema: Error al ejecutar Python

**Solución Windows:**
1. Si dice "python no se reconoce como comando":
   - Python no se instaló correctamente o no está en PATH
   - Reinstale Python asegurándose de marcar "Add Python to PATH"
2. Alternativamente, intente: `py servidor_ollama.py` en lugar de `python servidor_ollama.py`

**Solución macOS/Linux:**
1. Use `python3` en lugar de `python`
2. Si dice "command not found", instale Python según las instrucciones del Paso 3

### Problema: Error "ModuleNotFoundError"

**Solución:**
1. Falta instalar las dependencias
2. Ejecute nuevamente:
   ```
   pip install flask flask-cors requests
   ```
3. Si usa Mac/Linux:
   ```
   pip3 install flask flask-cors requests
   ```

---

## 6️⃣ PREGUNTAS FRECUENTES

### ¿Necesito conexión a internet para usar el sistema?

**No.** Una vez instalado todo (Ollama, Python, el modelo de IA), el sistema funciona completamente sin conexión a internet. Esto garantiza la privacidad total de los documentos.

### ¿Los datos salen de mi ordenador?

**No.** Todo el procesamiento ocurre localmente en su ordenador. Ningún dato se envía a internet ni a servidores externos. Esto es una ventaja clave para cumplimiento RGPD.

### ¿Cuánto espacio en disco ocupa todo?

- Ollama: ~200 MB
- Modelo llama3.2:3b: ~2 GB
- Python y dependencias: ~500 MB
- Total aproximado: ~3 GB

### ¿Puedo usar otros modelos de IA?

**Sí.** Puede descargar otros modelos con el comando:
```
ollama pull nombre_del_modelo
```

Modelos recomendados:
- `llama3.2:3b` - Equilibrio entre velocidad y precisión (recomendado)
- `mistral:7b` - Más preciso, más lento, requiere más RAM
- `phi3:mini` - Muy rápido, algo menos preciso

### ¿Cuántos documentos puedo procesar?

**Ilimitados.** No hay restricciones en el número de documentos que puede procesar. Cada documento tarda entre 30-90 segundos dependiendo de su longitud y complejidad.

### ¿Qué hago si necesito procesar documentos muy largos?

Para documentos de más de 10 páginas:
1. Divídalos en secciones
2. Procese cada sección por separado
3. Combine los resultados manualmente

Alternativamente, use un modelo más grande (mistral:7b) que maneja mejor documentos extensos.

### ¿Cómo actualizo el sistema?

Si le proporciono versiones actualizadas:
1. Detenga el servidor (Ctrl+C en la ventana de comandos)
2. Reemplace los archivos viejos por los nuevos en la carpeta "Anonimizador"
3. Reinicie el servidor

### ¿Es seguro dejar Ollama ejecutándose todo el tiempo?

**Sí.** Ollama es seguro y consume pocos recursos cuando no está procesando. Puede dejarlo ejecutándose en segundo plano.

### ¿Qué navegador debo usar?

Cualquier navegador moderno funciona:
- Chrome (recomendado)
- Firefox
- Edge
- Safari

### ¿Puedo usar el sistema en varios ordenadores?

**Sí.** Debe instalar todo el software (Ollama, Python, modelo, dependencias) en cada ordenador. Los archivos del sistema (servidor_ollama.py y anonimizador_ollama.html) puede copiarlos libremente.

---

## 📞 SOPORTE ADICIONAL

Si encuentra problemas que no están cubiertos en esta guía:

1. Verifique que todos los requisitos del sistema se cumplan
2. Revise la sección "Solución de Problemas" detenidamente
3. Anote el mensaje de error exacto que aparece
4. Verifique la ventana del servidor para ver si hay mensajes de error
5. Consulte con el administrador del sistema o soporte técnico

---

## 🔒 NOTAS DE SEGURIDAD Y PRIVACIDAD

- **Confidencialidad**: La tabla de correspondencias es CONFIDENCIAL. Guárdela en ubicaciones seguras con acceso restringido.
- **Privacidad**: Todo el procesamiento es local. Ningún dato sale de su ordenador.
- **RGPD**: Este sistema está diseñado para cumplir con el RGPD. El documento anonimizado no contiene datos personales.
- **Backup**: Haga copias de seguridad de las tablas de correspondencias regularmente.
- **Acceso**: Limite el acceso al sistema solo a personal autorizado.

---

## 📝 REGISTRO DE CAMBIOS

**Versión 3.0** (Actual)
- Implementación de procesamiento con IA local usando Ollama
- Detección mejorada de entidades mediante modelos de lenguaje
- Interfaz renovada con estado en tiempo real
- Mayor precisión en la detección de datos personales

---

Este sistema fue desarrollado específicamente para el proyecto de Alegaciones a la Ley de Turismo de Canarias, garantizando el cumplimiento del RGPD en el tratamiento de documentos que contienen datos personales.

**Fecha de creación de esta guía**: Octubre 2025
**Versión del sistema**: 3.0
