# CENTRALIDADES EN GRAFOS: GUÍA VISUAL RÁPIDA

## Resumen de 2 Minutos

```
┌─────────────────────────────────────────────────────────────────┐
│                    CENTRALIDADES DE GRAFO                       │
└─────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────┐
│ 1️⃣  CENTRALIDAD DE GRADO (DEGREE CENTRALITY)                     │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Pregunta: "¿Cuántos amigos tengo?"                             │
│                                                                  │
│  Visualización Simple:                                          │
│                                                                  │
│       Alice ---- Bob ---- Charlie                               │
│         │       / │ \       |                                   │
│       Diana ----  |   Eve ---/                                  │
│                   |                                              │
│                 Frank                                            │
│                                                                  │
│  Grado de cada persona:                                         │
│    Alice:    2 amigos directo (Bob, Diana)                     │
│    Bob:      4 amigos directos (Alice, Charlie, Diana, Frank)  │
│    Charlie:  2 amigos directos (Bob, Eve)                      │
│    Diana:    2 amigos directas (Alice, Bob)                    │
│    Eve:      2 amigos directos (Charlie, Bob)                  │
│    Frank:    1 amigo directo (Bob)                             │
│                                                                  │
│  Conclusión:                                                    │
│    Bob es el más CONECTADO (grado=4)                           │
│    Frank es el más AISLADO (grado=1)                           │
│                                                                  │
│  Uso:                                                           │
│    ✓ Encontrar influenciadores "de masas"                      │
│    ✓ Identificar clientes VIP por cantidad de relaciones       │
│    ✓ Detectar nodos importantes por volumen                    │
│                                                                  │
│  Desventaja:                                                    │
│    ✗ No ve si es "puente" entre grupos                         │
│    ✗ Un nodo aislado puede conectar dos grandes grupos         │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────┐
│ 2️⃣  CENTRALIDAD DE INTERMEDIACIÓN (BETWEENNESS CENTRALITY)      │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Pregunta: "¿Cuántos caminos cortos pasan a través de mí?"     │
│                                                                  │
│  Visualización Simple (CON PUENTE):                             │
│                                                                  │
│    Grupo A                   Grupo B                            │
│    ───────                   ───────                            │
│    Alice                      Eve                               │
│      │                          │                               │
│    Bob ────────── DIANA ────── Frank                            │
│      │                          │                               │
│    Charlie                     George                           │
│                                                                  │
│  Análisis de caminos:                                           │
│    Para que Alice hable con Eve, DEBE pasar por: Alice→Bob→... │
│    Para que Alice hable con Frank, DEBE pasar por: Alice→...→  │
│    DIANA (cualquier camino entre Grupo A y B pasa por DIANA)   │
│                                                                  │
│  Intermediación de cada persona:                                │
│    Alice:    0.0  (solo habla con su grupo)                    │
│    Bob:      0.3  (conecta grupos, pero local)                 │
│    Charlie:  0.0  (solo habla con su grupo)                    │
│    DIANA:    0.6  🌉 MUY ALTO - es el PUENTE CRÍTICO           │
│    Eve:      0.0  (solo habla con su grupo)                    │
│    Frank:    0.0  (solo habla con su grupo)                    │
│    George:   0.0  (solo habla con su grupo)                    │
│                                                                  │
│  Conclusión:                                                    │
│    DIANA es CRÍTICA: si desaparece, Grupo A y B se desconectan │
│    Bob también es importante (intermediación moderada)         │
│                                                                  │
│  Uso:                                                           │
│    ✓ Encontrar PUNTOS CRÍTICOS de la red                       │
│    ✓ Identificar nodos que actúan como "puentes"              │
│    ✓ Detectar infraestructura clave (servidores, routers)     │
│    ✓ Análisis de riesgo (qué falla si esto desaparece)        │
│                                                                  │
│  Ventaja:                                                       │
│    ✓ Ve la estructura global de la red                         │
│    ✓ Detecta nodos críticos con pocas conexiones             │
│                                                                  │
│  Desventaja:                                                    │
│    ✗ Computacionalmente más costosa                            │
│    ✗ Un nodo puede ser puente pero poco conectado              │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────┐
│ 🔄 COMPARACIÓN LADO A LADO                                       │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Aspecto         │ GRADO        │ INTERMEDIACIÓN                │
│  ──────────────────────────────────────────────────────────────│
│  Pregunta        │ ¿Cuántos?    │ ¿Qué tan importante?         │
│  Escala          │ LOCAL        │ GLOBAL                       │
│  Mide            │ Conexiones   │ Caminos que pasan            │
│  Rango           │ 0 a N-1      │ 0 a 1                        │
│  Significa alto  │ Popular      │ CRÍTICO                      │
│  Uso             │ Influencers  │ Puntos de fallo              │
│  Costo           │ Rápido (O(n))│ Lento (O(n³))                │
│                                                                  │
│  CASO ESPECIAL:                                                 │
│  ┌────────────────────────────────────────────────────────────┐│
│  │ Alice: Grado alto (5 amigos)                               ││
│  │        Intermediación baja (no es puente)                  ││
│  │        → Popular pero no crítico                            ││
│  │                                                              ││
│  │ Diana: Grado bajo (1-2 amigos)                             ││
│  │        Intermediación alta (conecta dos grupos)            ││
│  │        → Poca conexiones pero MUY CRÍTICA                  ││
│  │        → Si desaparece se rompe la red                     ││
│  │                                                              ││
│  │ Charlie: Grado alto + Intermediación alta                  ││
│  │          → INFLUENCER GLOBAL ⭐ Más importante             ││
│  └────────────────────────────────────────────────────────────┘│
│                                                                  │
└──────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────┐
│ 🎯 APLICACIONES A CONECTA MÓVIL                                  │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  CASO 1: Detectar SIM-BOX (Fraude)                              │
│  ────────────────────────────────────────                        │
│    Patrón: Nodo recibe MUCHAS llamadas, envía POCAS             │
│    Métrica: Grado entrada ALTO + Grado salida BAJO              │
│    + Intermediación BAJA (aislado en un grupo)                  │
│    Acción: BLOQUEAR                                             │
│                                                                  │
│  CASO 2: Encontrar Influenciadores (Referidos)                 │
│  ────────────────────────────────────────────                   │
│    Patrón: Nodo con muchas conexiones                           │
│    Métrica: Grado ALTO + Intermediación ALTA                    │
│    Acción: Ofrecerle descuentos por referidos                  │
│                                                                  │
│  CASO 3: Detectar Vulnerabilidades (Riesgos)                   │
│  ────────────────────────────────────────────                   │
│    Patrón: Nodo que es puente entre áreas                       │
│    Métrica: Intermediación ALTA                                 │
│    Acción: Monitorear intensidad de tráfico                     │
│            (si falla, se corta la comunicación)                │
│                                                                  │
│  CASO 4: Clientes Normales (Baseline)                          │
│  ────────────────────────────────                               │
│    Patrón: Pocas conexiones, no es puente                       │
│    Métrica: Grado BAJO + Intermediación BAJA                    │
│    Acción: Monitoreo normal                                     │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────┐
│ 📊 FÓRMULAS (Para los curiosos)                                  │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  GRADO (Degree Centrality):                                     │
│  ───────────────────────────                                    │
│    C_D(v) = deg(v) / (n - 1)                                   │
│                                                                  │
│    donde:                                                       │
│      deg(v) = número de conexiones del nodo v                  │
│      n = número total de nodos                                 │
│      (n-1) = máximo posible de conexiones                      │
│                                                                  │
│  INTERMEDIACIÓN (Betweenness Centrality):                       │
│  ──────────────────────────────────────────                     │
│    C_B(v) = Σ { σ(s,t|v) / σ(s,t) }                            │
│                                                                  │
│    donde:                                                       │
│      σ(s,t) = número total de caminos cortos entre s y t      │
│      σ(s,t|v) = número de caminos cortos que pasan por v      │
│      Σ = sumatorio sobre todos los pares (s,t)                │
│                                                                  │
│  Versión normalizada: Dividir entre máximo posible             │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘

═══════════════════════════════════════════════════════════════════

## CÓMO USAR EN NETWORKX

```python
import networkx as nx

# Crear grafo
G = nx.Graph()
G.add_edges_from([('A', 'B'), ('B', 'C'), ('A', 'C')])

# GRADO
grado = nx.degree_centrality(G)
print(grado)  # {'A': 0.666, 'B': 1.0, 'C': 0.666}

# INTERMEDIACIÓN
intermediacion = nx.betweenness_centrality(G)
print(intermediacion)  # {'A': 0.0, 'B': 0.0, 'C': 0.0} (no hay puentes en triángulo)
```

═══════════════════════════════════════════════════════════════════

## REGLA DE ORO

```
┌─────────────────────────────────────────────────────────────┐
│                      NUNCA USES UNA SOLA                    │
│                                                              │
│  Si necesitas encontrar influenciadores:                   │
│    → Usa GRADO (rápido) + INTERMEDIACIÓN (preciso)         │
│                                                              │
│  Si necesitas detectar puntos de fallo:                    │
│    → INTERMEDIACIÓN (obligatorio)                          │
│                                                              │
│  Si necesitas detección de fraude:                         │
│    → GRADO entrada + GRADO salida + INTERMEDIACIÓN         │
│      + variables temporales (fecha activación)             │
│      + variables de consumo (datos, minutos)               │
│                                                              │
│  LAS DOS JUNTAS SON MÁS POTENTES                           │
└─────────────────────────────────────────────────────────────┘
```

═══════════════════════════════════════════════════════════════════
