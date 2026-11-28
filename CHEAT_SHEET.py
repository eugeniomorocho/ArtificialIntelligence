"""
╔════════════════════════════════════════════════════════════════════════════════╗
║                     AUTOENCODER, GRAFOS, NODE2VEC - CHEAT SHEET                ║
║                      (Snippets rápidos para clase)                             ║
╚════════════════════════════════════════════════════════════════════════════════╝
"""

# =============================================================================
# 1. AUTOENCODER - Concepto Rápido
# =============================================================================

"""
¿QUÉ ES UN AUTOENCODER?

Entrada = Salida (eso es el "auto")

    DATOS NORMALES              DATOS ANÓMALOS
    
    [100, 2.5, 8]              [5, 0, 0]
         ↓                            ↓
      Comprimir                   Comprimir
         ↓                            ↓
    [código_1,                  [??? ← No sabe qué hacer]
     código_2,                       ↓
     código_3]                   Reconstruir
         ↓                            ↓
      Expandir                   [85, 1.5, 4]  ← Completamente distinto
         ↓                            ↓
    [100, 2.5, 8]              ERROR GRANDE = ALERTA
         ↑
    Error = 0
    ✓ Éxito
"""

# CÓDIGO MÍNIMO:
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler

# Preparar
escalador = StandardScaler()
X_train_scaled = escalador.fit_transform(X_train)
X_test_scaled = escalador.transform(X_test)

# Crear autoencoder (entrada=salida)
ae = MLPRegressor(hidden_layer_sizes=(2,), activation='relu', random_state=42)
ae.fit(X_train_scaled, X_train_scaled)  # ← entrada = salida

# Usar
X_reconstruido = ae.predict(X_test_scaled)
error = ((X_test_scaled - X_reconstruido) ** 2).mean(axis=1)
umbral = np.percentile(error[etiquetas_test == 0], 90)
alertas = error > umbral


# =============================================================================
# 2. GRAFOS - Concepto Rápido
# =============================================================================

"""
¿QUÉ ES UN GRAFO?

ESTRUCTURA:
    
    Nodos = Puntos (líneas telefónicas)
    Aristas = Conexiones (llamadas entre líneas)
    
    EJEMPLO:
        L01 ---- L02
        /  \    /  \
       /    \  /    \
      L03   L04      L05
       \    /  \    /
        \  /    \  /
        L06      L07

CENTRALIDAD DE GRADO:
    = Número de vecinos
    = ¿Cuántos amigos tengo?
    
    L04 tiene 4 vecinos (L01, L02, L03, L05, L06)
    → Grado alto = popular localmente

CENTRALIDAD DE INTERMEDIACIÓN:
    = Cuántas rutas cortas pasan por mí
    = ¿Qué tan importante soy como puente?
    
    Si L04 desaparece, muchos pares de nodos
    no pueden alcanzarse entre sí
    → Intermediación alta = crítico para la red
"""

# CÓDIGO MÍNIMO:
import networkx as nx

# Crear
G = nx.Graph()
G.add_nodes_from(['L01', 'L02', 'L03', 'L04', 'L05'])
G.add_edges_from([('L01', 'L04'), ('L02', 'L04'), ('L03', 'L04')])

# Calcular centralidades
grado = nx.degree_centrality(G)
intermediacion = nx.betweenness_centrality(G)

# Visualizar
pos = nx.spring_layout(G, seed=42)
nx.draw_networkx_nodes(G, pos, node_size=800)
nx.draw_networkx_edges(G, pos)
nx.draw_networkx_labels(G, pos)
plt.show()

# Comparar
print(f"L01: grado={grado['L01']}, intermediación={intermediacion['L01']}")
print(f"L04: grado={grado['L04']}, intermediación={intermediacion['L04']}")


# =============================================================================
# 3. NODE2VEC - Concepto Rápido
# =============================================================================

"""
¿QUÉ ES NODE2VEC?

Convertir nodos en vectores (embeddings)

ALGORITMO:

1. Random Walks (caminatas aleatorias):
   L01 → L04 → L05 → L04 → L01 → ...
   
2. Ver como "frases":
   Si L04 y L05 caminan juntas frecuentemente
   → Son similares estructuralmente
   
3. Crear embeddings:
   L04: [-0.1, 0.4, -0.8]
   L05: [-0.09, 0.42, -0.75]  ← Muy similares
   
   → Nodos cercanos en la red = Vectores cercanos

VISUALIZACIÓN 2D (t-SNE):

    L04  L05  (muy cercanos)
     •   •   ← Cluster 1: grupo conectado
     
    L10  L09  (muy cercanos)
     •   •   ← Cluster 2: grupo conectado
     
    (brecha grande entre clusters)
"""

# CÓDIGO MÍNIMO:
from sklearn.manifold import TSNE

# Generar random walks
def random_walk(grafo, inicio, longitud=10):
    caminata = [inicio]
    nodo = inicio
    for _ in range(longitud - 1):
        vecinos = list(grafo.neighbors(nodo))
        if vecinos:
            nodo = np.random.choice(vecinos)
            caminata.append(nodo)
    return caminata

caminatas = [random_walk(G, np.random.choice(list(G.nodes()))) for _ in range(100)]

# Crear embeddings (versión simple = co-ocurrencia normalizada)
def crear_embeddings(caminatas, nodos):
    embeddings = {}
    for nodo in nodos:
        vec = np.zeros(len(nodos))
        for i, otro in enumerate(nodos):
            # Contar co-ocurrencias
            for c in caminatas:
                for j in range(len(c)-1):
                    if c[j] == nodo and c[j+1] == otro:
                        vec[i] += 1
        # Normalizar
        if vec.sum() > 0:
            vec = vec / vec.sum()
        embeddings[nodo] = vec
    return embeddings

embeddings = crear_embeddings(caminatas, list(G.nodes()))

# Visualizar en 2D
X_2d = TSNE(n_components=2, random_state=42).fit_transform(
    np.array(list(embeddings.values()))
)
plt.scatter(X_2d[:, 0], X_2d[:, 1])
for i, nodo in enumerate(G.nodes()):
    plt.text(X_2d[i, 0], X_2d[i, 1], nodo)
plt.show()


# =============================================================================
# 4. COMPARACIÓN: CUÁNDO USAR CADA UNA
# =============================================================================

"""
╔═══════════════════════════════════════════════════════════════════════╗
║ TÉCNICA      │ ENTRADA           │ DETESTA      │ MEJOR PARA        ║
╠═══════════════════════════════════════════════════════════════════════╣
║ AUTOENCODER  │ Atributos         │ Anomalías    │ Churn, fraude     ║
║              │ (minutos, GB...)  │ desviaciones │ comportamental    ║
├───────────────────────────────────────────────────────────────────────┤
║ GRAFOS       │ Conexiones        │ Patrones     │ SIM-box, enlaces  ║
║              │ (quién llama a    │ estructurales│ raros,            ║
║              │  quién)           │ anómalos     │ comunidades       ║
├───────────────────────────────────────────────────────────────────────┤
║ NODE2VEC     │ Grafo +           │ Roles        │ Influencers,      ║
║              │ estructura        │ similares    │ recomendaciones   ║
└═══════════════════════════════════════════════════════════════════════╝

CONECTA MÓVIL:

1️⃣  AUTOENCODER
    Pregunta: ¿Este cliente cambió su consumo?
    Respuesta: Sí/No + % confianza
    Acción: Contactar antes de que cancele
    Validación: Comparar con modelo supervisado existente
    
2️⃣  GRAFOS
    Pregunta: ¿Este grupo de líneas tiene patrón de SIM-box?
    Respuesta: Sí/No + centralidades
    Acción: Investigar/desactivar si es fraude
    Validación: Muy difícil (sin casos confirmados)
    
3️⃣  NODE2VEC
    Pregunta: ¿Quién es similar a nuestros influencers?
    Respuesta: Lista de líneas + similitud
    Acción: Contactar para programa de referidos
    Validación: Fácil (es descriptivo, no predictivo)
"""

# DECISIÓN:
print("""
¿Cuál implementar primero con 1 equipo de 3 personas?

AUTOENCODER
✓ Urgencia: 8/10 (churn es crítico)
✓ Riesgo: 2/10 (peor caso = contactos innecesarios)
✓ Validación: 9/10 (modelo supervisado existente)
✓ Dificultad: 5/10 (mediana)
✓ Tiempo: 2-3 semanas
─────────────────────────────────────
TOTAL: 24/50 → ✅ GANADOR

GRAFOS
✗ Urgencia: 10/10 ($ que se pierde cada mes)
✗ Riesgo: 9/10 (desactivar líneas legítimas = legal)
✗ Validación: 1/10 (sin casos confirmados)
✗ Dificultad: 6/10 (medianal-alta)
✗ Tiempo: 3-4 semanas
─────────────────────────────────────
TOTAL: 10/50 → ❌ Posponer

NODE2VEC
? Urgencia: 3/10 (programa referidos, no crisis)
? Riesgo: 2/10 (contactar no daña)
? Validación: 5/10 (difícil medir incremento real)
? Dificultad: 7/10 (implementación compleja)
? Tiempo: 4-5 semanas
─────────────────────────────────────
TOTAL: 8/50 → ❌ Próximo trimestre
""")


# =============================================================================
# 5. MATRIZ DE CONFUSIÓN (Autoencoder)
# =============================================================================

"""
Después de entrenar:

                 Predicción Positiva    Predicción Negativa
                 (Alerta)                (Sin alerta)
                 
Real Positivo    ✓ TP                   ✗ FN
(Anomalía)       Detectado bien          Perdimos uno
                 
Real Negativo    ✗ FP                   ✓ TN
(Normal)         Falsa alerta            Bien silencio


MÉTRICAS:

Precisión = TP / (TP + FP)
"De las alertas, ¿cuántas son correctas?"

Recall = TP / (TP + FN)
"De las anomalías reales, ¿cuántas detectamos?"

F1 = 2 * (Precisión * Recall) / (Precisión + Recall)
"Balance entre precisión y recall"


EN CONECTA MÓVIL:

Queremos RECALL alto:
"No puedo perder un cliente que se va a ir"
(Mejor tener falsas alarmas que no detectar nada)

Queremos PRECISIÓN aceptable:
"Pero tampoco quiero contactar a todos constantemente"
(O pierdo credibilidad)

Trade-off: Ajustar umbral
- Umbral bajo → Más alertas → Más FP (malas)
- Umbral alto → Menos alertas → Más FN (peor)
"""


# =============================================================================
# 6. TIPS PARA LA CLASE
# =============================================================================

TIPS = """
✅ AUTOENCODER:
   - Mostrar en la pizarra: entrada = salida (concepto clave)
   - Ejecutar paso por paso (pausar en cada gráfico)
   - Aclarar: "Menor error en train ≠ mejor modelo"
   - Mencionar: umbral = decisión de negocio, no matemática

✅ GRAFOS:
   - DIBUJAR EN LA PIZARRA primero (antes de código)
   - Hacer que estudiantes digan quién tiene más amigos
   - Luego mostrar el código
   - Destacar: L04 no tiene más grado pero sí más intermediación

✅ NODE2VEC:
   - Random walk = andar borracho por la red (analogía)
   - Embedding = "si caminas juntos, eres parecido"
   - t-SNE = Proyección a 2D (como mapa del mundo)
   - No es magia: es simplemente co-ocurrencia

✅ COMPARATIVA:
   - Dejar que lean tabla primero (1 minuto)
   - Luego preguntar: "¿Cuál harían ustedes?"
   - Después mostrar la recomendación (AUTOENCODER)
   - Explicar por qué las otras fallan

✅ GENERAL:
   - Usar colores en terminal (si lo soporta)
   - Parar en cada gráfico (5 segundos de silencio)
   - Hacer preguntas (no monólogo)
   - "¿Qué ves en este gráfico?" → Dejar responder
   - Tiempo: Mejor corto y bien vs largo y lento
"""

print(TIPS)


# =============================================================================
# 7. PREGUNTAS PARA HACER EN CLASE
# =============================================================================

PREGUNTAS = """
AUTOENCODER:
  P1: "Si cambio de 2 a 10 neuronas en el bottleneck, ¿qué pasa?"
      (R: Error más bajo, pero pierde capacidad de detectar anomalías)
      
  P2: "¿Por qué necesito percentil 90 en calibración?"
      (R: Porque calibración es "normal", establece baseline)
      
  P3: "¿Cómo cambiaría el modelo si hubiera datos de 2 años?"
      (R: Más datos = mejor, pero seasonal patterns complicado)

GRAFOS:
  P1: "¿Qué pasaría si desapareciera L04?"
      (R: La red se partiría en dos componentes)
      
  P2: "L05 tiene menos conexiones que L04, pero ¿es menos importante?"
      (R: Depende del objetivo - local vs global)
      
  P3: "¿Cómo construiría este grafo de datos reales?"
      (R: CDR → contar llamadas → umbral → aristas)

NODE2VEC:
  P1: "¿Cuántos random walks necesito?"
      (R: Regla práctica 10-100 por nodo, depende de tamaño)
      
  P2: "¿Por qué dos nodos similares tienen embeddings parecidos?"
      (R: Porque caminan juntos frecuentemente)
      
  P3: "¿Puedo usar esto para predecir quién compra?"
      (R: No, es descriptivo (similar). Node2Vec solo dice "parecidos")

COMPARATIVA:
  P1: "¿Por qué recomendamos AUTOENCODER si GRAFOS es más urgente?"
      (R: Porque grafos es más riesgoso sin validación)
      
  P2: "¿Qué haríamos si AUTOENCODER no funciona?"
      (R: Volvemos a modelo supervisado existente + fallback plan)
      
  P3: "¿Cuándo pasamos a GRAFOS?"
      (R: Cuando tengamos casos confirmados de fraude)
"""

print(PREGUNTAS)


# =============================================================================
# 8. EJERCICIO PRÁCTICO (Si hay tiempo extra)
# =============================================================================

EJERCICIO = """
EJERCICIO EN VIVO (10-15 minutos):

Escenario: Tienes 50 clientes. 10 cancelaron el mes pasado.
¿Qué harías con autoencoder?

PASOS:
1. Entrenar con los 40 que no cancelaron (histórico limpio)
2. Predecir en todos los 50
3. Ver si los 10 que cancelaron tienen error alto
4. Si YES → Autoencoder funciona (adelantaría la alerta)
   Si NO → Autoencoder no funciona (hay más que comportamiento)

CONCLUSIÓN:
"Este es exactamente lo que el modelo supervisado existente hace.
El autoencoder que propongo hace lo MISMO pero MÁS TEMPRANO
porque detecta cambios antes de que sean obvios en agregados."

META: Que vean que autoencoder = anomalía temporal
No es "lo que hará" sino "cuándo lo hará"
"""

print(EJERCICIO)
