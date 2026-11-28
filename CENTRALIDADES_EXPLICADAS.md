# Centralidades Explicadas para Clase

## 📊 Resumen Rápido

### Centralidad de Grado
**Pregunta:** ¿Cuántos vecinos directos tiene este nodo?

**Fórmula:**
```
Centralidad_Grado(v) = número_conexiones(v) / (total_nodos - 1)
```

**Ejemplo:**
- Nodo L04: 4 conexiones → 4/9 = **0.4444**
- Nodo L05: 2 conexiones → 2/9 = **0.2222**

**En Conecta Móvil:**
- Cliente que llama a muchas personas (marketing de boca en boca)
- SIM-box que recibe muchas llamadas de diferentes orígenes

---

### Centralidad de Intermediación
**Pregunta:** ¿Es este nodo un puente entre otros nodos?

**Concepto visual:**
```
La intermediación cuenta cuántos caminos cortos entre OTROS nodos pasan por ti
```

**Ejemplo simple:**
```
Grafo A ←→ [L04] ←→ Grafo B
          (puente)

L04 tiene intermediación ALTA porque:
- Muchos pares de nodos (uno en A, otro en B) necesitan pasar por L04
```

**En Conecta Móvil:**
- Cliente que conecta dos redes (influencer crítico)
- Patrón fraudulento que enlaza esquemas de telefonía

---

## 🎯 La Diferencia Clave

| Aspecto | Grado | Intermediación |
|---------|-------|----------------|
| **Mide** | Conexiones directas | Rol de puente/broker |
| **Escala** | LOCAL | GLOBAL |
| **Pregunta** | ¿Cuántos amigos? | ¿Soy necesario para conectar? |
| **Fórmula** | grado / (n-1) | suma(caminos_por_v / caminos_totales) |
| **Rango** | 0 a 1 | 0 a 1 |

---

## 📋 Tabla de Nuestro Grafo de Conexiones

```
nodo  Conexiones  Grado  Intermediación  Tipo
─────────────────────────────────────────────────────────
L04      4        0.44      0.50         Hub local
L07      4        0.44      0.50         Hub local
L01      3        0.33      0.00         Periférico
L02      3        0.33      0.00         Periférico
L03      3        0.33      0.00         Periférico
L08      3        0.33      0.00         Periférico
L09      3        0.33      0.00         Periférico
L10      3        0.33      0.00         Periférico
L05      2        0.22      0.56         PUENTE ⚠️
L06      2        0.22      0.56         PUENTE ⚠️
```

---

## 🔍 Interpretación de Pares Especiales

### L04 (Alto grado, Medio intermediación)
- ✅ Conectado a 4 nodos (el 44% del grafo)
- ⚠️ Pero otros nodos pueden hablar sin pasar por L04
- **Rol:** Hub local con redundancia

### L05 (Bajo grado, Alto intermediación)
- ⚠️ Solo 2 conexiones directas
- ✅ **MUY importante:** muchos caminos pasan por L05
- **Rol:** Puente crítico / punto vulnerable

**Comparación:**
```
L04: "Tengo muchos amigos pero no soy imprescindible"
L05: "Tengo pocos amigos pero soy EL puente entre dos grupos"
```

---

## 💡 Código en NetworkX

```python
# Calcular centralidad de grado
grado = nx.degree_centrality(G)
# Resultado: {'L01': 0.33, 'L04': 0.44, 'L05': 0.22, ...}

# Calcular centralidad de intermediación
intermediacion = nx.betweenness_centrality(G, normalized=True)
# Resultado: {'L01': 0.00, 'L04': 0.50, 'L05': 0.56, ...}
```

---

## 🎓 Para Explicar en Clase

### Analogía Familiar
Imagina una red de amigos en un pueblo:

1. **Grado alto** = La persona que conoce a MUCHOS en el pueblo
   - Podría ser un político, profesor, dueño de tienda
   - Todos lo conocen

2. **Intermediación alta** = La persona que conecta GRUPOS que no se conocen
   - Podría ser un taxista que viaja entre pueblos
   - Si desaparece, dos pueblos quedan desconectados

3. **Ambas altas** = Líder indiscutible (todos lo conocen y es imprescindible)

4. **Ambas bajas** = Persona periférica (pocos lo conocen, no es importante para la red)

---

## ⚠️ Limitaciones

### Centralidad de Grado
- ❌ No ve contexto: 1000 amigos pero todos se conocen entre sí = grado alto pero no importante
- ✅ Útil para: contar influencia directa

### Centralidad de Intermediación
- ❌ Puede ser lenta en grafos muy grandes (10M nodos = problema)
- ✅ Útil para: encontrar cuellos de botella

---

## 🚀 Próximos Pasos

1. Ver gráficos del notebook coloreando nodos por:
   - Grado (escala: azul=bajo, rojo=alto)
   - Intermediación (escala: azul=bajo, rojo=alto)

2. Notar que los colores **no siempre coinciden**:
   - L04 y L07: colorados por grado, amarillos por intermediación
   - L05 y L06: blancos por grado, colorados por intermediación

3. Conclusion: **necesitas ambas métricas** para entender la red completamente
