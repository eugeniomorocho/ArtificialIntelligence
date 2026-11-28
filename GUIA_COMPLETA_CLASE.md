# 📚 GUÍA COMPLETA DE TUTORIALES PARA CLASE

## ¿Qué tienes y cómo usarlo en clase?

Te he preparado **4 notebooks principales** + **3 documentos de referencia** para explicar cada técnica paso a paso durante tu clase.

---

## 📋 NOTEBOOKS EDUCATIVOS (Abre estos en Jupyter)

### 1. **Tutorial_Autoencoder.ipynb** (20 KB)
**Tiempo de clase:** 25-30 minutos

**Qué enseña:**
- Concepto: ¿Qué es un autoencoder?
- Preparación de datos con StandardScaler
- Entrenamiento con MLPRegressor
- Cálculo de error de reconstrucción
- Detección de anomalías (umbral en percentil 95)
- Comparación con PCA

**Cómo usarlo:**
1. Abre el notebook en Jupyter
2. Ejecuta celda por celda (no todo de una vez)
3. Los print() te van a dar explicaciones en cada paso
4. Muestra el gráfico de errores y la tabla de alertas

**Concepto clave para explicar:**
> "El autoencoder aprende a comprimir datos normales. Si ve algo anormal, el error de reconstrucción es alto. Eso es una alerta."

---

### 2. **Tutorial_Grafos_NetworkX.ipynb** (22 KB)
**Tiempo de clase:** 30-35 minutos

**Qué enseña:**
- Concepto: ¿Qué es un grafo?
- Crear nodos y aristas (conexiones)
- Visualización con spring_layout
- **CENTRALIDAD DE GRADO** (¿Cuántos amigos tengo?)
- **CENTRALIDAD DE INTERMEDIACIÓN** (¿Soy un puente?)
- Comparación visual lado a lado
- Aplicación a detección de SIM-box

**Cómo usarlo:**
1. Abre el notebook
2. Ejecuta paso a paso (hay 7 pasos claramente marcados)
3. Presta atención a las dos visualizaciones que comparan grado vs intermediación
4. Muestra la tabla final con ambas métricas

**Concepto clave para explicar:**
> "El grado me dice cuántos amigos tengo. La intermediación me dice si soy un puente entre grupos. Alguien puede tener pocas conexiones pero ser CRÍTICO."

**Nuevas características (que acabo de agregar):**
- Explicaciones más detalladas de cada centralidad
- Tabla comparativa visual
- Dos gráficos lado a lado mostrando la diferencia
- Ejemplo de detección de fraude aplicado

---

### 3. **Tutorial_Node2Vec.ipynb** (19 KB)
**Tiempo de clase:** 25-30 minutos

**Qué enseña:**
- Concepto: ¿Qué es Node2Vec?
- Random walks manuales (el concepto central)
- Generación de embeddings
- Cálculo de similitud entre nodos
- Visualización con t-SNE
- Interpretación de embeddings

**Cómo usarlo:**
1. Abre el notebook
2. Muestra primero qué es un random walk (concepto visual)
3. Ejecuta celda por celda
4. Enfatiza que los embeddings capturan la "personalidad" del nodo

**Concepto clave para explicar:**
> "Simulamos caminatas aleatorias en el grafo. Si dos nodos aparecen juntos en muchas caminatas, sus embeddings serán similares. Así capturamos posición estructural."

---

### 4. **Comparativa_Tecnicas.ipynb** (17 KB)
**Tiempo de clase:** 10-15 minutos (al final)

**Qué enseña:**
- Tabla comparativa de las 3 técnicas
- Análisis de urgencia vs complejidad
- Validabilidad de cada iniciativa
- **RECOMENDACIÓN FINAL: AUTOENCODER primero**

**Cómo usarlo:**
1. Abre al final de la clase
2. Muestra la tabla de comparación
3. Explica por qué recomendamos AUTOENCODER
4. Menciona que SIM-box y Node2Vec vienen después

**Concepto clave para explicar:**
> "Con los datos de Conecta Móvil, el autoencoder es más validable hoy. SIM-box necesita casos confirmados. Node2Vec tiene 2.8 millones de nodos (escala)."

---

## 📖 DOCUMENTOS DE REFERENCIA RÁPIDA

### 5. **CENTRALIDADES_VISUAL_REFERENCE.md**
**Uso:** Tabla de referencia visual que puedes proyectar

Contiene:
- Diagramas ASCII de ejemplos sencillos
- Tabla de comparación grado vs intermediación
- Fórmulas matemáticas (si alguien pregunta)
- Regla de oro: "Nunca uses una sola"

**Cómo usarlo:**
- Abre durante Tutorial_Grafos_NetworkX.ipynb
- Proyéctalo si alguien no entiende la diferencia
- Usa como cheat-sheet mentalmente

---

### 6. **README_TUTORIALES.md**
**Uso:** Índice de qué hace cada cosa

Contiene:
- Timing de cada tutorial
- Objetivos de aprendizaje
- Variables clave a explicar

---

## 🎯 ESTRUCTURA SUGERIDA DE TU CLASE (90 minutos)

### **Bloque 1: Introducción (5 minutos)**
- Presenta el caso: Conecta Móvil tiene 3 problemas
- Hoy aprenderemos a evaluar cada uno

### **Bloque 2: Autoencoder (25-30 minutos)**
1. Abre Tutorial_Autoencoder.ipynb
2. Explica: Autoencoder = red neuronal que aprende normalidad
3. Ejecuta celda por celda
4. Muestra: "Estos son los clientes sospechosos de cancelación"

### **Bloque 3: Grafos y Centralidades (30-35 minutos)**
1. Abre Tutorial_Grafos_NetworkX.ipynb
2. Explica: Grafo = red de llamadas entre líneas
3. Ejecuta pasos 1-3: construcción y visualización
4. **Pausa importante:** Proyecta CENTRALIDADES_VISUAL_REFERENCE.md
5. Explica: "Grado = popular, Intermediación = puente"
6. Ejecuta pasos 4-5: calcular ambas métricas
7. Muestra: "Aquí detectamos SIM-box"

### **Bloque 4: Node2Vec (25-30 minutos)**
1. Abre Tutorial_Node2Vec.ipynb
2. Explica: "Caminamos aleatoriamente en el grafo"
3. Ejecuta celda por celda
4. Muestra: "Estos embeddings capturan la 'posición' de cada línea"

### **Bloque 5: Decisión (10-15 minutos)**
1. Abre Comparativa_Tecnicas.ipynb
2. Muestra la tabla
3. Explica por qué **AUTOENCODER es primero**
4. Pregunta: "¿Preguntas antes de que termine?"

**Total: 95-115 minutos** ✓

---

## 🎓 CARACTERÍSTICAS ESPECIALES DE ESTOS NOTEBOOKS

### ✅ Código Descomprimido
```python
# ❌ MALO (una línea, difícil de seguir)
grado = nx.degree_centrality(grafo)
intermediacion = nx.betweenness_centrality(grafo)
df = pd.DataFrame([{'nodo': n, 'g': grado[n], 'i': intermediacion[n]} for n in grafo.nodes()])

# ✅ BUENO (paso a paso, fácil de entender)
grado = nx.degree_centrality(grafo)
print("Calculando grado...")

intermediacion = nx.betweenness_centrality(grafo)
print("Calculando intermediación...")

datos = []
for nodo in grafo.nodes():
    datos.append({'nodo': nodo, 'grado': grado[nodo], 'intermediacion': intermediacion[nodo]})

df = pd.DataFrame(datos)
print(df)
```

### ✅ Muchos Print() Descriptivos
Cada notebook tiene narrativa en texto que explica qué está pasando:
```python
print("PASO 3: VISUALIZAR EL GRAFO")
print("=" * 80)
print("Estamos creando un diagrama visual...")
# ... código ...
print("✓ Grafo visualizado correctamente")
```

### ✅ ASCII Diagrams
Conceptos complejos se muestran como diagramas ASCII antes del código:
```
Grupo A                   Grupo B
───────                   ───────
Alice                      Eve
  │                          │
Bob ────────── DIANA ────── Frank
```

### ✅ Tablas Claras
Resultados se muestran en tablas formateadas, no solo números sueltos:
```
   Nodo     │ Conexiones │ Grado Norm │ Interpretación
   ---------|------------|------------|---------------------------------
   Alice    │     2      │   0.5000   │ ⭐ MUY POPULAR
   Bob      │     1      │   0.2500   │ 👥 CONECTADO
```

---

## 🚀 TIPS PARA EJECUTAR EN CLASE

1. **Tienes Jupyter abierto con kernel Python 3.9+**
   ```bash
   pip install numpy pandas matplotlib networkx scikit-learn
   ```

2. **Cuando ejecutes Tutorial_Autoencoder.ipynb:**
   - Pausa después de entrenar el autoencoder
   - Pregunta: "¿Alguien ve por qué el error es bajo aquí y alto allá?"

3. **Cuando ejecutes Tutorial_Grafos_NetworkX.ipynb:**
   - Muestra el gráfico después del Paso 3
   - Luego pregunta: "¿Quién creen que es más importante: Alice o Bob?"
   - Espera respuestas
   - Luego ejecuta Paso 4A (grado) → "Ah, por cantidad de conexiones, Bob"
   - Luego ejecuta Paso 4B (intermediación) → "Pero por rol en la red, Diana"

4. **Cuando ejecutes Tutorial_Node2Vec.ipynb:**
   - Muestra el t-SNE plot
   - Pregunta: "¿Por qué están agrupados así?"
   - Respuesta: "Su posición en el grafo es similar"

5. **Cuando muestres Comparativa_Tecnicas.ipynb:**
   - Enfatiza: "Hoy aprueban la técnica, mañana la implementan en producción"

---

## 📊 ARCHIVOS EN TU CARPETA

```
/Users/eugenio/Documents/ArtificialIntelligence/

✓ Tutorial_Autoencoder.ipynb           (20 KB) ← ABRE ESTO EN CLASE 1
✓ Tutorial_Grafos_NetworkX.ipynb       (22 KB) ← ABRE ESTO EN CLASE 2
✓ Tutorial_Node2Vec.ipynb              (19 KB) ← ABRE ESTO EN CLASE 3
✓ Tutorial_Centralidades_Simples.ipynb (16 KB) ← REFERENCIA (opcional)
✓ Comparativa_Tecnicas.ipynb           (17 KB) ← ABRE ESTO AL FINAL
✓ CENTRALIDADES_VISUAL_REFERENCE.md    (18 KB) ← PROYECTA SI NECESITAS
✓ README_TUTORIALES.md                 (7 KB)  ← Índice rápido
```

---

## 🎁 LO ESPECIAL SOBRE ESTOS TUTORIALES

### Para TI (el profesor):
- Cada notebook es **ejecutable celda por celda** sin preps
- Código está descomprimido = **fácil de modificar on-the-fly**
- Mucho texto descriptivo = **no necesitas acordarte de qué dice cada variable**
- Visualizaciones inline = **no necesitas abrir ventanas extra**

### Para TUS ESTUDIANTES:
- Pueden correr los notebooks después de clase
- Código está comentado y explicado
- No es un código de producción: es DIDÁCTICO
- Aprenden el concepto + la sintaxis de NetworkX/sklearn/etc

### NUEVO ESTA VEZ:
- He mejorado Tutorial_Grafos_NetworkX.ipynb con:
  - Explicaciones más largas de cada centralidad
  - Tabla comparativa lado a lado
  - Dos gráficos simultáneos mostrando la diferencia
  - Aplicación clara a detección de fraude
- He creado Tutorial_Centralidades_Simples.ipynb como referencia rápida
- He creado CENTRALIDADES_VISUAL_REFERENCE.md para proyectar

---

## ✅ PRÓXIMAS ACCIONES

1. **Abre Tutorial_Autoencoder.ipynb** y ejecuta una celda para verificar que funciona
2. **Abre Tutorial_Grafos_NetworkX.ipynb** y llega hasta el Paso 5
3. **Abre CENTRALIDADES_VISUAL_REFERENCE.md** en tu editor
4. **Practica la clase:** 90 minutos, 5 bloques

¿Necesitas que modifique algo de los notebooks antes de la clase?
