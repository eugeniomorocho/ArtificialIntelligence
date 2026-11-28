# Plan de Clase: Centralidades de Grado e Intermediación
## 25-30 minutos (módulo dentro de clase completa)

---

## ⏱️ TIMING Y ESTRUCTURA

```
00:00 - 05:00  → Concepto: Grado
05:00 - 10:00  → Concepto: Intermediación  
10:00 - 15:00  → Comparación y por qué son diferentes
15:00 - 25:00  → Visualización en notebook + tabla
25:00 - 30:00  → Preguntas y aplicación en Conecta Móvil
```

---

## MINUTO 00-05: CENTRALIDAD DE GRADO

### Qué proyectar/mostrar:
1. Abre `CENTRALIDADES_EXPLICADAS.md` → Sección "Centralidad de Grado"
2. Muestra la fórmula: `Grado(v) = conexiones(v) / (n-1)`
3. Muestra la tabla visual con L04 y L05

### Qué decir:
*"La centralidad de grado responde una pregunta simple: ¿cuántos vecinos directos tiene este nodo?*

*Mira a L04: tiene 4 conexiones. En un grafo de 10 nodos, eso es 4/9 = 0.44.*

*Significa que L04 está conectado al 44% de todos los nodos.*

*Es como en un pueblo: si conoces a mucha gente directamente, tienes grado alto. Es una medida LOCAL."*

### Código a ejecutar:
```python
grado = nx.degree_centrality(G)
print(grado)  # {'L01': 0.33, 'L04': 0.44, 'L05': 0.22, ...}
```

### Pregunta al estudiante:
*"L04 tiene grado 0.44 y L05 tiene grado 0.22. ¿Quién es más importante? ... No sabemos aún."*

---

## MINUTO 05-10: CENTRALIDAD DE INTERMEDIACIÓN

### Qué proyectar/mostrar:
1. Abre `CENTRALIDADES_EXPLICADAS.md` → Sección "Centralidad de Intermediación"
2. Muestra la visualización ASCII del "PUENTE"
3. Explica con el ejemplo: "Si L05 desaparece, dos grupos se desconectan"

### Qué decir:
*"La intermediación es diferente. No cuenta vecinos. Pregunta: ¿soy un puente?*

*Un puente es importante porque muchos caminos pasan por ti. Si te quitas, la red se rompe.*

*L05 tiene solo 2 vecinos (grado 0.22), pero es CRÍTICO porque conecta dos partes de la red.*

*Si L05 se va, L01-L04 no pueden hablar con L06-L10. Es una medida GLOBAL."*

### Código a ejecutar:
```python
intermediacion = nx.betweenness_centrality(G, normalized=True)
print(intermediacion)  # {'L01': 0.0, 'L04': 0.5, 'L05': 0.56, ...}
```

### Pregunta al estudiante:
*"¿Ven L05 y L06? Tienen grado bajo (0.22) pero intermediación alta (0.56). ¿Por qué?"*

---

## MINUTO 10-15: COMPARACIÓN (LA PARTE CLAVE)

### Qué proyectar/mostrar:
1. Abre `CENTRALIDADES_EXPLICADAS.md` → Sección "Diferencia Clave"
2. Muestra la tabla comparativa
3. Proyecta `CENTRALIDADES_VISUAL_ASCII.md` → "Ejemplo 1 vs Ejemplo 2"

### Qué decir:
*"Este es el punto más importante: **son métricas DIFERENTES**.*

*GRADO responde: ¿Cuántos amigos tengo? (LOCAL)*
*INTERMEDIACIÓN responde: ¿Soy imprescindible? (GLOBAL)*

*Un ejemplo familiar:*
*- En un pueblo, el dueño de la tienda (L04) tiene grado alto: todo el mundo lo conoce.*
*- Pero el taxista (L05) tiene intermediación alta: conecta el pueblo con la ciudad.*

*Si la tienda cierra, otros pueden ir a otras tiendas.*
*Si el taxista desaparece, nadie puede ir a la ciudad.*

*¿Quién es más importante? Depende de lo que preguntes."*

### Tabla a mostrar:
```
┌────────────────────┬──────────────────┬─────────────────────────┐
│ Aspecto            │ Grado            │ Intermediación          │
├────────────────────┼──────────────────┼─────────────────────────┤
│ Pregunta           │ ¿Cuántos amigos? │ ¿Soy un puente?         │
│ Escala             │ LOCAL            │ GLOBAL                  │
│ Fórmula            │ k(v) / (n-1)     │ Σ[σ(s,t|v)/σ(s,t)]     │
│ Rango              │ [0, 1]           │ [0, 1]                  │
│ Complejidad        │ Rápido           │ Más lento               │
└────────────────────┴──────────────────┴─────────────────────────┘
```

---

## MINUTO 15-25: VISUALIZACIÓN EN NOTEBOOK

### Archivo:
`./Unit 5. Machine Learning as an AI Component/5.3 Unsupervised learning/Clase_3/Trabajo_3/Resolucion_practica.ipynb`

### Celdas a ejecutar (EN ORDEN):
1. **Celda 24** (Markdown): "Concepto 1: Centralidad de Grado"
   - Lee en voz alta la fórmula
   - Muestra la tabla

2. **Celda 25** (Markdown): "Concepto 2: Centralidad de Intermediación"
   - Lee el ejemplo del puente
   - Explica por qué L05 está "en el centro"

3. **Celda 26** (Markdown): "Diferencia Clave"
   - Muestra tabla visual
   - Lee la aplicación en Conecta Móvil

4. **Celda 27** (Markdown): "¿Qué vamos a calcular?"
   - Preview visual de lo que sigue

5. **Celda 29** (Code): Cálculo de centralidades
   - Ejecuta
   - Muestra resultados diccionarios
   - Comenta: "Estos números son los que vimos en la teoría"

6. **Celda 30** (Code): Visualización del grafo
   - Muestra grafo dibujado
   - Comenta: "Miren las posiciones: L04 y L07 en el centro, L05 y L06 en el medio"

7. **Celda 31** (Code): Tabla final con grado e intermediación
   - Muestra tabla lado a lado
   - Señala diferencias:
     - L04: grado alto, intermediación media
     - L05: grado bajo, intermediación **muy** alta

### Qué notar durante ejecución:
```
✓ La tabla está ordenada por GRADO descendente (no por nodo alfabético)
✓ Los nodos con grado 4 (L04, L07) están en el top
✓ Los nodos con grado 2 (L05, L06) están abajo EN GRADO
✓ Pero EN INTERMEDIACIÓN, L05 y L06 están ARRIBA
✓ Esto demuestra que son métricas independientes
```

### Código a ejecutar:
```python
# PASO 1: Calcular
grado = nx.degree_centrality(G)
intermediacion = nx.betweenness_centrality(G, normalized=True)

# PASO 2: Ver resultados
print("GRADO:", grado)
print("INTERMEDIACIÓN:", intermediacion)

# PASO 3: Tabla
centralidades = pd.DataFrame({
    'nodo': sorted(G.nodes()),
    'grado': [grado[n] for n in sorted(G.nodes())],
    'intermediacion': [intermediacion[n] for n in sorted(G.nodes())]
})

# PASO 4: Ordenar por grado
centralidades_por_grado = centralidades.sort_values('grado', ascending=False)
print(centralidades_por_grado)
```

---

## MINUTO 25-30: PREGUNTAS Y APLICACIÓN

### Pregunta 1 (Comprensión básica):
*"¿Cuál es la diferencia entre grado e intermediación?"*

**Respuesta esperada:**
*"Grado cuenta conexiones directas, intermediación mide si eres un puente."*

---

### Pregunta 2 (Comparación):
*"L04 tiene grado 0.44 e intermediación 0.50.*
*L05 tiene grado 0.22 e intermediación 0.56.*
*¿Quién es más importante?"*

**Respuesta esperada:**
*"Depende. L04 tiene más amigos. L05 es más crítico para conectar la red."*

---

### Pregunta 3 (Aplicación a Conecta Móvil):
*"Para un programa de REFERIDOS (influencia comercial), ¿qué métrica usarían?"*

**Respuesta esperada:**
*"GRADO. Alguien con muchas conexiones directas puede referir a más gente."*

---

### Pregunta 4 (Aplicación a Conecta Móvil):
*"Para detectar FRAUDE (SIM-box), ¿qué métrica usarían?"*

**Respuesta esperada:**
*"INTERMEDIACIÓN + PATRÓN. Una línea que conecta dos grupos de fraude tendría intermediación alta, pero NO haría llamadas salientes propias."*

---

### Pregunta 5 (Pensamiento crítico):
*"¿Por qué no usamos SOLO grado?"*

**Respuesta esperada:**
*"Porque un nodo puede tener muchas conexiones pero no ser imprescindible. Necesitas la vista global."*

---

## 📊 DOCUMENTOS DE REFERENCIA

Mantén abiertos en paralelo (en pestañas o ventanas):

1. **CENTRALIDADES_EXPLICADAS.md**
   - Referencia rápida
   - Analogías
   - Cuando necesites recordar una fórmula

2. **CENTRALIDADES_VISUAL_ASCII.md**
   - Cuando necesites mostrar ejemplos visuales
   - Diagramas ASCII
   - Código Python

3. **FORMULAS_CENTRALIDADES_IMPRIMIR.txt**
   - Para proyectar (formato limpio)
   - Fórmulas grandes y legibles
   - Tabla de resultados

4. **El Notebook**
   - Código ejecutable
   - Visualizaciones en tiempo real

---

## 🎯 PUNTOS CLAVE A ENFATIZAR

✅ **Punto 1:** Grado = LOCAL, Intermediación = GLOBAL

✅ **Punto 2:** Son independientes (un nodo puede tener uno alto y otro bajo)

✅ **Punto 3:** NetworkX calcula esto automáticamente

✅ **Punto 4:** En Conecta Móvil, necesitas AMBAS para diferentes problemas

✅ **Punto 5:** L05 y L06 son puentess críticos a pesar de tener pocas conexiones

---

## ⚠️ ERRORES COMUNES EN ESTUDIANTES

**Error 1:** Confundir grado con intermediación
- **Corrección:** Proyecta la tabla comparativa y L05 vs L04

**Error 2:** Pensar que "alto grado = importante siempre"
- **Corrección:** Muestra que L04 (grado 0.44) tiene menos intermediación que L05 (0.56)

**Error 3:** No entender por qué L05 está "en el centro" si tiene pocas conexiones
- **Corrección:** Dibuja el grafo sin L05 y muestra que se desconecta

**Error 4:** Pensar que intermediación es más importante
- **Corrección:** Explica que depende del problema (influencia vs estructura)

---

## 🎓 EXTENSIÓN (Si hay tiempo)

Si los estudiantes entienden rápido y hay tiempo:

1. **Grafo dirigido:**
   *"¿Qué pasaría si las llamadas fuesen direccionales? (L04→L05 ≠ L05→L04)*
   *Tendríamos que contar direcciones diferentes."*

2. **Grafo ponderado:**
   *"¿Y si no todas las llamadas son iguales? (L04→L05 sucede 100 veces, L04→L06 sucede 1 vez)*
   *Podríamos ponderar las aristas por frecuencia."*

3. **Nodo2Vec:**
   *"NetworkX también permite embeddings que capturan tanto grado como intermediación en un vector."*

---

## 📝 CHECKLIST PRE-CLASE

Antes de empezar:

- [ ] Notebook abierto en Jupyter o VS Code
- [ ] CENTRALIDADES_EXPLICADAS.md abierto (para referencia)
- [ ] FORMULAS_CENTRALIDADES_IMPRIMIR.txt impreso o visible
- [ ] Grafo de conexiones cargado (CSV disponible)
- [ ] Python + NetworkX + Pandas + Matplotlib instalados
- [ ] Verificar que Celda 29 calcula sin errores
- [ ] Verificar que Celda 30 dibuja el grafo correctamente
- [ ] Tener ejemplos de respuestas a preguntas memorizadas

---

## 🏁 CIERRE

*"Recuerden: grado cuenta amigos, intermediación mide puentes. Ambos son importantes, responden preguntas distintas. En Conecta Móvil, necesitarían ambas métricas juntas."*
