# Visualización ASCII de Centralidades

## Ejemplo 1: GRADO Alto, Intermediación Baja
```
        L02
        / \
       /   \
      L01   L04 ← Yo
       \   / \
        \ /   L05
        L03

GRADO L04: 4/9 = 0.44 ✓✓✓✓ (todos me conocen cerca)
INTERMEDIACIÓN L04: 0.00 ✗ (pero puedo hablar sin pasar por otros)

ANALOGÍA: Soy popular en mi grupo, pero mi grupo es uno solo.
```

---

## Ejemplo 2: GRADO Bajo, Intermediación Alta
```
Grupo A              Grupo B
(L01-L04)   L05      (L06-L10)
            ↑
        PUENTE

Todos estos caminos pasan por L05:
L01 → L05 → L06
L02 → L05 → L07
L03 → L05 → L08
L04 → L05 → L09
         → L10

GRADO L05: 2/9 = 0.22 ✗ (solo 2 amigos directos)
INTERMEDIACIÓN L05: 0.56 ✓✓✓✓✓ (imprescindible para conectar)

ANALOGÍA: Tengo pocos amigos, pero soy EL puente entre dos ciudades.
Si desaparezco, nadie en Ciudad A puede hablar con nadie en Ciudad B.
```

---

## Ejemplo 3: AMBAS Altas
```
         L02 ← Muchos amigos
         /|\
        / | \
       /  |  \
      L01-L04 ← Yo
       \  |  /
        \ | /
         \|/
         L03

Y ADEMÁS soy puente entre grupos:

Grupo A ←→ L04 ←→ Grupo B

GRADO L04: 0.50+ (muchas conexiones)
INTERMEDIACIÓN L04: 0.50+ (también soy puente)

ANALOGÍA: Soy popular Y soy imprescindible. Soy el líder indiscutible.
```

---

## Ejemplo 4: AMBAS Bajas
```
     Grupo Principal
        L01-L10
            |
            |
           L05 ← Yo (aislado)
           / \
          /   \
        (mis   (mis
         2     2
         únicos únicos
         amigos) amigos)

GRADO L05: 0.22 ✗ (muy pocos amigos)
INTERMEDIACIÓN L05: 0.00 ✗ (no soy puente)

ANALOGÍA: Tengo pocos amigos y no soy importante. Soy periférico.
```

---

## Fórmula Visualizada: Centralidad de Grado

```
                 Conexiones de L04
                 
                     ┌─────┐
                     │ L01 │
                     └──┬──┘
                        │
         ┌──────────────┴──────────────┐
         │                            │
      ┌──┴──┐                      ┌──┴──┐
      │ L02 │                      │ L03 │
      └─────┘                      └─────┘
         │                            │
         └────────┬─────────────┬─────┘
                  │             │
                ┌─┴─┐         ┌─┴─┐
                │L04│────────→│ ? │  ← Nodos conectados
                └───┘         └───┘

FÓRMULA:
Centralidad_Grado(L04) = (conexiones de L04) / (total nodos - 1)
                       = 4 / 9
                       = 0.4444

Interpretación: L04 está conectado al 44% de los nodos
```

---

## Fórmula Visualizada: Centralidad de Intermediación

```
Escenario: ¿Cuántos caminos CORTOS entre otros pares pasan por L05?

Grupo A                   Grupo B
L01     \\                // L06
L02      \\              //  L07
L03   ———→ L05 ————→     L08
L04      //              \\  L09
        //                \\ L10

CÁLCULO:
- Camino L01→L06: Pasa por L05 ✓
- Camino L01→L07: Pasa por L05 ✓
- Camino L02→L08: Pasa por L05 ✓
- ... (5 caminos más)
- Camino L01→L02: NO pasa por L05 ✗ (están en el mismo grupo)

Suma de (caminos_por_L05 / total_caminos_en_grafo)
= 10+ caminos importantes / 20 caminos totales
= 0.56 (intermediación normalizada)

Interpretación: L05 es CRÍTICO. Elimínalo y el grafo se divide.
```

---

## Comparación Visual: Nuestro Grafo de Conexiones

### Tabla Coloreada (conceptual)
```
╔══════╦════════╦═════════════════╦══════════════╦═══════════════╗
║ Nodo ║ Grado  ║ Intermediación  ║   Rol        ║  Fraude Risk  ║
╠══════╬════════╬═════════════════╬══════════════╬═══════════════╣
║ L04  ║ 0.44🔴 ║      0.50🟡    ║  Hub Local   ║   Medio       ║
║ L07  ║ 0.44🔴 ║      0.50🟡    ║  Hub Local   ║   Medio       ║
║ L05  ║ 0.22🟡 ║      0.56🔴    ║  PUENTE ⚠️   ║   ALTO        ║
║ L06  ║ 0.22🟡 ║      0.56🔴    ║  PUENTE ⚠️   ║   ALTO        ║
║ L01  ║ 0.33⚪ ║      0.00⚪    ║  Periférico  ║   Bajo        ║
║ L02  ║ 0.33⚪ ║      0.00⚪    ║  Periférico  ║   Bajo        ║
║ L03  ║ 0.33⚪ ║      0.00⚪    ║  Periférico  ║   Bajo        ║
║ L08  ║ 0.33⚪ ║      0.00⚪    ║  Periférico  ║   Bajo        ║
║ L09  ║ 0.33⚪ ║      0.00⚪    ║  Periférico  ║   Bajo        ║
║ L10  ║ 0.33⚪ ║      0.00⚪    ║  Periférico  ║   Bajo        ║
╚══════╩════════╩═════════════════╩══════════════╩═══════════════╝

Leyenda:
🔴 = Alto (>0.4)
🟡 = Medio (0.2-0.4)
⚪ = Bajo (<0.2)
```

---

## ¿Qué Verás en el Notebook?

### Gráfico 1: Nodos Coloreados por GRADO
```
     (Rojo = Mucho grado)

        L04🔴
       / | \
      /  |  \
    L01  |  L07🔴
     |\ /|  / |
     | X | /  |
     |/ \|/   |
    L02  L03 L05
     _____|_____
         / \
        /   \
      L06   L08-L10

L04 y L07 están ROJOS (grado alto)
L05 y L06 están PÁLIDOS (grado bajo)
```

### Gráfico 2: Nodos Coloreados por INTERMEDIACIÓN
```
     (Rojo = Mucha intermediación)

        L04⚪
       / | \
      /  |  \
    L01  |  L07⚪
     |\ /|  / |
     | X | /  |
     |/ \|/   |
    L02  L03 L05🔴
     _____|_____
         / \
        /   \
      L06🔴  L08-L10

L05 y L06 están ROJOS (intermediación alta)
L04 y L07 están PÁLIDOS (intermediación media)
```

**CLAVE:** Los colores NO coinciden → necesitas ambas métricas

---

## Analogía Final: Empresa vs Red Social

### Una persona con GRADO Alto, Intermediación Baja
```
Departamento de Ventas
     Jefe ← Yo
    / | \
   /  |  \
  V1  V2  V3

Tengo muchos reportes directos (grado).
Pero todos reportan a Finanzas, no pasan por mí (intermediación baja).
Soy importante LOCALMENTE, no globalmente.
```

### Una persona con GRADO Bajo, Intermediación Alta
```
        CEO
        |
   ┌────┴────┐
   |         |
 Ventas    Producto
   |         |
   └────┬────┘
        |
        Yo ← Consultor Externo
        
   Soy conectado a solo 2 departamentos (grado bajo).
   Pero TODOS los proyectos entre Ventas y Producto pasan por mí (intermediación alta).
   Soy importante GLOBALMENTE, soy imprescindible.
```

---

## Código para Visualizar Esto en Python

```python
# Si quisieras dibujar los nodos coloreados

import networkx as nx
import matplotlib.pyplot as plt

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

pos = nx.spring_layout(G, seed=42)

# Gráfico 1: Por grado
grado = nx.degree_centrality(G)
colores_grado = [grado[n] for n in G.nodes()]
nx.draw_networkx(G, pos, ax=ax1, node_color=colores_grado, cmap='YlOrRd')
ax1.set_title('Coloreado por GRADO')

# Gráfico 2: Por intermediación
intermed = nx.betweenness_centrality(G, normalized=True)
colores_intermed = [intermed[n] for n in G.nodes()]
nx.draw_networkx(G, pos, ax=ax2, node_color=colores_intermed, cmap='YlOrRd')
ax2.set_title('Coloreado por INTERMEDIACIÓN')

plt.show()
```

Verás que los nodos que son ROJOS en un gráfico NO lo son en el otro.
Eso confirma que son métricas diferentes midiendo propiedades diferentes.
