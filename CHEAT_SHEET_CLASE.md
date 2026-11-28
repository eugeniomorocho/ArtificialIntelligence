# CHEAT SHEET: CENTRALIDADES DURANTE LA CLASE

## ⏱️ TIMING EXACTO POR BLOQUE

```
BLOQUE 1 (5 min)        | Introducción: "Conecta Móvil tiene 3 problemas"
BLOQUE 2 (25-30 min)    | Tutorial_Autoencoder.ipynb
BLOQUE 3 (30-35 min)    | Tutorial_Grafos_NetworkX.ipynb + ESTE CHEAT SHEET
BLOQUE 4 (25-30 min)    | Tutorial_Node2Vec.ipynb
BLOQUE 5 (10-15 min)    | Comparativa_Tecnicas.ipynb → AUTOENCODER GANA
                        |
TOTAL: 95-115 minutos ✓
```

---

## 🎯 LAS 2 CENTRALIDADES (EXPLICACIÓN RÁPIDA)

### CENTRALIDAD DE GRADO
```
Pregunta: "¿Cuántos amigos tengo?"

    A ---- B ---- C ---- D
    
  Grado de A: 1 (solo B)
  Grado de B: 2 (A y C)
  Grado de C: 2 (B y D)
  Grado de D: 1 (solo C)
  
  B y C son más POPULARES
```

**Código:**
```python
grado = nx.degree_centrality(grafo)
```

**Uso en Conecta:**
- Encontrar clientes VIP (muchas conexiones = influyentes)
- Programa de referidos

---

### CENTRALIDAD DE INTERMEDIACIÓN
```
Pregunta: "¿Cuántos caminos pasan a través de mí?"

Grupo A              Grupo B
Alice               Eve
  │                  │
  Bob ---- DIANA ---- Frank
  │                  │
Charlie             George

Cualquier camino de A a B DEBE pasar por DIANA
→ Intermediación de DIANA = ALTA = es un PUENTE
```

**Código:**
```python
intermediacion = nx.betweenness_centrality(grafo)
```

**Uso en Conecta:**
- Detectar puntos críticos de la red
- Encontrar infraestructura clave
- Identificar vulnerabilidades

---

## 🔄 COMPARACIÓN VISUAL (PROYECTA ESTO SI DICEN "No entiendo")

```
                        GRADO              INTERMEDIACIÓN
                        ─────              ──────────────
Pregunta                "¿Cuántos?"        "¿Qué tan importante?"
Escala                  LOCAL              GLOBAL  
Mide                    Conexiones         Caminos que pasan
Significado alto        POPULAR            CRÍTICO
Uso                     Influencers        Puntos de fallo
Velocidad               Rápido             Lento

CASO ESPECIAL:
─────────────
Alice: Grado alto (5 amigos)
       Intermediación baja
       → Popular pero NO crítico

Diana: Grado bajo (1-2 amigos)
       Intermediación alta  
       → Poca conexiones pero MUY CRÍTICA
```

---

## 🎓 FRASES CLAVE PARA DECIR

**Cuando expliques GRADO:**
> "El grado es simple: cuántos amigos directos tienes. Alice tiene 2, Bob tiene 4. Así de fácil."

**Cuando expliques INTERMEDIACIÓN:**
> "La intermediación es más interesante: ¿cuántos caminos pasan por ti? Si tú desapareces, ¿se rompe la red?"

**Cuando compares:**
> "No es lo mismo tener muchos amigos que ser un puente. Bob puede tener 2 amigos pero conectar dos grupos enormes."

**Al detectar SIM-Box:**
> "Un SIM-box recibe muchas llamadas pero envía pocas. Tiene grado entrada alto pero grado salida bajo. Y baja intermediación porque está aislado."

**Al mostrar los gráficos lado a lado:**
> "Miren: a la izquierda, nodos grandes = muchas conexiones. A la derecha, nodos rojos = pasan muchos caminos por aquí. Totalmente diferente."

---

## 📊 TABLA RÁPIDA (COPIA ESTO EN TU MENTE)

```
PERSONA   GRADO   INTERMEDIACIÓN   TIPO DE NODO
─────────────────────────────────────────────────
Alice     Medio   Bajo             Persona normal
Bob       Alto    Medio            Algo importante
Charlie   Bajo    Bajo             Periférico
Diana     Bajo    ALTO             🌉 PUENTE CRÍTICO
Eve       Medio   Bajo             Persona normal
```

---

## 🚨 SI ALGUIEN NO ENTIENDE

**"No veo la diferencia entre grado e intermediación"**
→ Respuesta: "Mira este diagrama:
```
  Alice --- Bob --- Charlie
   |               /
   +---- Diana ----+

Alice y Bob tienen grado 2.
Diana tiene grado 2 también.

Pero si Diana desaparece, Alice y Charlie se desconectan.
Si Bob desaparece, Alice se queda sin comunicación.

La intermediación mide ESO: criticidad para conectar grupos.
```

---

**"¿En qué se parece esto a Conecta?"**
→ Respuesta: "Reemplaza personas con líneas de telefonía. 
Reemplaza amistades con llamadas frecuentes.
Ahora:
- Grado alto = línea que llama mucho (cliente activo)
- Intermediación alta = línea que conecta áreas (crítica)
- Grado entrada alto + salida baja = línea sospechosa (SIM-box?)"

---

**"¿Cuál es más importante?"**
→ Respuesta: "Ambas. Usa grado para marketing (influencers).
Usa intermediación para riesgos y fraude.
Juntas son más poderosas."

---

## 📱 DETECCIÓN DE SIM-BOX (APLICACIÓN REAL)

```
Patrón típico de SIM-box:

L04 ← L01
L04 ← L02
L04 ← L03
L04 ← L05
L04 ← L06
L04 ← L07
L04 ← L08
L04 ← L09
L04 ← L10
(9 llamadas entrantes)

L04 → ??? (casi ninguna salida)

Métrica de L04:
  Grado entrada: 0.9 (MUY ALTO)
  Grado salida: 0.1 (MUY BAJO)
  Intermediación: 0.05 (BAJA - no es puente)
  
CONCLUSIÓN: Bloquear línea L04
```

---

## 🎬 DURANTE LA CLASE

### Mientras ejecutas Paso 4A (Grado):
1. Ejecuta la celda
2. Pregunta: "¿Quién tiene el grado más alto?"
3. Esperarespuesta
4. Muestra la tabla

### Mientras ejecutas Paso 4B (Intermediación):
1. Ejecuta la celda
2. Pregunta: "Ahora, ¿quién es el puente?"
3. Esperarespuesta  
4. Muestra la tabla coloreada

### Mientras ejecutas Paso 5 (Comparación):
1. Muestra los DOS gráficos lado a lado
2. Pregunta: "¿Por qué diferentes?"
3. Respuesta: "Porque miden cosas diferentes"

---

## 🎁 REGALO: CÓDIGO PARA COPIAR-PEGAR

Si alguien quiere hacerlo en casa:

```python
import networkx as nx
import matplotlib.pyplot as plt

# Crear grafo
G = nx.Graph()
G.add_edges_from([
    ('Alice', 'Bob'),
    ('Alice', 'Charlie'),
    ('Bob', 'Charlie'),
    ('Bob', 'Diana'),
    ('Diana', 'Eve')
])

# Calcular centralidades
grado = nx.degree_centrality(G)
intermediacion = nx.betweenness_centrality(G)

# Mostrar
for nodo in G.nodes():
    print(f"{nodo}: grado={grado[nodo]:.2f}, intermediación={intermediacion[nodo]:.4f}")

# Visualizar
pos = nx.spring_layout(G, seed=42)
nx.draw(G, pos, with_labels=True, node_color='lightblue', 
        node_size=1500, edge_color='gray')
plt.show()
```

---

## ✅ CHECKLIST ANTES DE CLASE

- [ ] Abre Jupyter en /Users/eugenio/Documents/ArtificialIntelligence
- [ ] Carga Tutorial_Grafos_NetworkX.ipynb
- [ ] Ejecuta hasta Paso 3 (visualización del grafo)
- [ ] Verifica que los gráficos aparecen
- [ ] Ten este CHEAT SHEET abierto en un editor (o impreso)
- [ ] Prepara proyector/pantalla para mostrar lado a lado
- [ ] Verifica que CENTRALIDADES_VISUAL_REFERENCE.md se ve bien (si necesitas proyectarlo)

---

## 🎯 OBJETIVO DE LA CLASE (DICE ESTO AL FINAL)

> "Aprendimos que un grafo es una red de conexiones. 
> Que la centralidad de grado nos dice quién es popular.
> Que la centralidad de intermediación nos dice quién es crítico.
> Que con esto podemos detectar fraude, encontrar influenciadores y analizar riesgos.
> Y que en Conecta Móvil, esto nos ayuda a priorizar proyectos."

---

## 📞 DATOS DE CONECTA MÓVIL (PARA CONTEXTO)

- 2.8 millones de líneas activas
- 9 millones de llamadas + mensajes diarios
- Nunca hizo análisis de red formal antes
- 3 iniciativas compitiendo por 1 cupo en roadmap trimestral
- Equipo de Andrés: 3 personas

**Tres opciones:**
1. SIM-Box detection (urgente, difícil validar)
2. Churn early detection (con autoencoder)
3. Influencer identification (node2vec, 2.8M nodos)

**Nuestra recomendación:** AUTOENCODER (opción 2) porque:
- Mas validable (comparar con modelo supervisado existente)
- Menos riesgo (no tiene que desactivar líneas incorrectas)
- Más rápido de implementar

---

## 🎓 FRASES DE CIERRE

**Opción 1:** "Hoy vimos la teoría. La próxima clase, implementamos en código real."

**Opción 2:** "Estos tutoriales están en la carpeta. Pueden practicar en casa."

**Opción 3:** "¿Preguntas sobre grafos, centralidades o cómo aplica esto a Conecta?"

---

**Fin del Cheat Sheet. Éxito en la clase! 🚀**
