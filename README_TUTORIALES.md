# 📚 Índice Completo: Tutoriales para Clase

## Archivos Creados

### 1️⃣ Tutorial_Autoencoder.ipynb (20 KB)
**Objetivo:** Explicar autoencoders como detectores de anomalías
- Concepto con diagramas ASCII
- Preparación de datos sintéticos (100 clientes)
- Entrenamiento paso a paso
- Cálculo de error de reconstrucción
- Definición de umbral
- Generación de alertas
- Comparación con PCA
- ⏱️ Tiempo de clase: 20-30 minutos

**Código**: Todo descomprimido, legible, con muchos print() explicativos

---

### 2️⃣ Tutorial_Grafos_NetworkX.ipynb (16 KB)
**Objetivo:** Entender grafos, centralidades y análisis de redes
- Crear grafo no dirigido (10 nodos, 15 aristas)
- Visualizar con spring layout
- Centralidad de Grado
- Centralidad de Intermediación
- Tabla comparativa
- **Análisis L04 vs L05** (3-5 frases como en rubrica)
- Visualizaciones lado a lado
- Detectar componentes conectadas
- ⏱️ Tiempo de clase: 25-35 minutos

**Código**: Paso a paso, con interpretaciones en cada cálculo

---

### 3️⃣ Tutorial_Node2Vec.ipynb (19 KB)
**Objetivo:** Generar embeddings de nodos y capturar posición en red
- Crear grafo ponderado
- Implementar random walks manualmente
- Generar matrix de co-ocurrencia
- Crear embeddings simplificados
- Calcular similitud coseno
- Visualizar con t-SNE en 2D
- Identificar influencers
- ⏱️ Tiempo de clase: 30-40 minutos

**Código**: Random walks paso a paso (sin librerías externas complejas)

---

### 4️⃣ Comparativa_Tecnicas.ipynb (17 KB)
**Objetivo:** Aplicar las 3 técnicas al caso de Conecta Móvil
- Tabla comparativa (entrada/salida/objetivo/validación)
- Análisis de viabilidad de cada iniciativa
- **Recomendación final:** AUTOENCODER
- Plan de implementación por trimestre
- Matriz de criterios con scoring
- Gráfico de puntuaciones
- ⏱️ Tiempo de clase: 15-20 minutos (presentación ejecutiva)

**Código**: Tablas, scoring, visualización de decisión

---

### 5️⃣ GUIA_TUTORIALES.txt (11 KB)
**Referencia rápida:**
- Resumen de cada notebook
- Punto clave para explicar en clase
- Ejemplo didáctico
- Estructura de clase (90-130 minutos)
- Requisitos técnicos
- Objetivos de aprendizaje

---

## 🎓 Cómo Usar en Clase

### Opción A: Clase Corta (90 minutos)
```
0-10 min:   Contexto Conecta Móvil (presentación)
10-45 min:  Tutorial_Autoencoder.ipynb
45-70 min:  Tutorial_Grafos_NetworkX.ipynb
70-90 min:  Comparativa_Tecnicas.ipynb
```

### Opción B: Clase Extendida (130 minutos)
```
0-10 min:   Contexto Conecta Móvil
10-45 min:  Tutorial_Autoencoder.ipynb
45-70 min:  Tutorial_Grafos_NetworkX.ipynb
70-100 min: Tutorial_Node2Vec.ipynb
100-120 min: Comparativa_Tecnicas.ipynb
120-130 min: Discusión grupal y preguntas
```

---

## ✅ Características Educativas

Todos los notebooks tienen:

1. **Conceptos con ASCII diagrams**
   - Visualización antes del código
   - Fórmulas explicadas
   - Analogías intuitivas

2. **Código legible y descomprimido**
   - Una acción por línea
   - Comentarios en cada paso
   - `print()` descriptivos
   - Sin comprensión de expresiones complejas

3. **Visualizaciones inmediatas**
   - Gráficos después de cálculos
   - Tablas de resultados
   - Comparativas lado a lado

4. **Aplicabilidad a Conecta Móvil**
   - Nomenclatura: líneas, llamadas, consumo
   - Datos sintéticos realistas
   - Métricas de negocio

5. **Determinístico y reproducible**
   - Semilla fija (np.random.seed(42))
   - Ejecución < 30 segundos
   - Resultados consistentes

---

## 📊 Datasets Utilizados

| Notebook | Nodos | Aristas | Observaciones | Tamaño |
|----------|-------|---------|---------------|--------|
| Autoencoder | - | - | 100 clientes | Pequeño |
| Grafos | 10 | 15 | - | Didáctico |
| Node2Vec | 10 | 15 | - | Didáctico |
| Comparativa | - | - | Tablas | Agregado |

✓ **Todos sintéticos** (didácticos, no datos reales)
✓ **Todos pequeños** (ejecución rápida)
✓ **Todos autónomos** (no dependencias externas)

---

## 🎯 Objetivos de Aprendizaje

Los estudiantes aprenderán:

1. ✓ Qué es un autoencoder y por qué detecta anomalías
2. ✓ Qué son grafos, nodos, aristas y centralidades
3. ✓ Qué son random walks y embeddings
4. ✓ Cuándo usar cada técnica (casos de uso)
5. ✓ Cómo evaluar qué iniciativa es más viable
6. ✓ Trade-offs: validabilidad vs urgencia vs riesgo

---

## 💻 Requisitos Técnicos

```bash
pip install numpy pandas matplotlib scikit-learn networkx
```

**Versiones mínimas:**
- Python 3.9+
- numpy 1.20+
- pandas 1.3+
- matplotlib 3.3+
- scikit-learn 0.24+
- networkx 2.6+

---

## 🚀 Próximos Pasos

1. Revisar cada notebook (ejecución completa)
2. Adaptar ejemplos a tu contexto
3. Preparar slides adicionales si necesitas
4. Practicar timing completo
5. Preparar respuestas a preguntas esperadas

---

## 📝 Notas Importantes

### Para el Autoencoder Tutorial
- Cambiar datos en Paso 1 si quieres más/menos clientes
- Ajustar número de neuronas en bottleneck (hoy: 2)
- Umbral (hoy percentil 90) se puede variar

### Para el Grafos Tutorial
- Visualización con spring_layout() es aleatoria
  - Usar `seed=42` para reproducibilidad
  - Si se ve mal, cambiar `k` y `iterations`

### Para el Node2Vec Tutorial
- Random walks con semilla determinística
- Matriz de co-ocurrencia es simple (versión educativa)
  - En producción usarías gensim.models.Word2Vec
  - Pero aquí mostramos el concepto sin Black Box

### Para la Comparativa
- Scoring es indicativo (pueden cambiar pesos)
- Recomendación es clara: AUTOENCODER
- Pero cada empresa tendrá su propia matriz

---

## 🎬 Timing Sugerido por Elemento

| Elemento | Duración | Tips |
|----------|----------|------|
| Introducción | 10 min | Escribir en pizarra el problema |
| Autoencoder | 35 min | Ejecutar celda por celda, pausar en gráficos |
| Grafos | 25 min | Dibujar en pizarra ANTES del notebook |
| Node2Vec | 30 min | Explicar random walk con ejemplo manual |
| Comparativa | 20 min | Dejar que estudiantes lean tabla primero |
| Discusión | 10-20 min | Preguntas abiertas (si hay tiempo) |

---

## ❓ Preguntas Esperadas de Estudiantes

**Sobre Autoencoder:**
- ¿Qué pasa si cambio el número de neuronas?
- ¿Cómo elijo el umbral en la práctica?
- ¿Funciona con datos en tiempo real?

**Sobre Grafos:**
- ¿Qué es mejor: grado o intermediación?
- ¿Cómo construyo el grafo de llamadas?
- ¿Qué pasa si el grafo es muy grande?

**Sobre Node2Vec:**
- ¿Cuántas dimensiones debería usar?
- ¿Cuántos random walks necesito?
- ¿Es igual a embeddings de Word2Vec?

**Sobre Decisión:**
- ¿Por qué no hacer todos a la vez?
- ¿Qué riesgo tiene empezar con autoencoder?
- ¿Cuándo pasamos a grafos?

---

## 📚 Referencias Usadas

- Scikit-learn MLPRegressor: detectores de anomalías
- NetworkX: análisis de grafos
- Node2Vec: paper Grover & Leskovec (2016)
- Concepto: "Three initiatives, one slot" (HBR-style decision case)

---

## 🔗 Ubicación de Archivos

Todos los archivos están en:
```
/Users/eugenio/Documents/ArtificialIntelligence/
```

Notebooks listos para ejecutar desde VS Code o Jupyter Notebook

---

**Versión:** 1.0
**Fecha:** Noviembre 2024
**Autor:** Generado con Copilot
**Uso:** Educativo - Clase sobre técnicas de ML (Autoencoder, Grafos, Node2Vec)
