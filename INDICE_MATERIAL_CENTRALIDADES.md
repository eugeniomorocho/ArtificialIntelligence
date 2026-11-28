# 📚 Índice Completo: Material de Centralidades para Clase

**Fecha:** Preparado para explicar Centralidad de Grado e Intermediación en NetworkX
**Tiempo total de clase:** 25-30 minutos (módulo dentro de clase completa)
**Público:** Estudiantes de ingeniería de datos, nivel pre-grado

---

## 🎯 ¿QUÉ ENCONTRARÁS AQUÍ?

Este material explica **por qué los nodos están en el centro de un grafo** cuando no es alfabético.

**La respuesta:** La centralidad de intermediación mide si eres un puente, no solo conteo de conexiones.

---

## 📋 ARCHIVOS DISPONIBLES

### 1️⃣ **PLAN_CLASE_CENTRALIDADES.md** ← **EMPIEZA AQUÍ**
**Uso:** Plan paso a paso para 30 minutos de clase
**Contiene:**
- Timing exacto (minuto por minuto)
- Qué proyectar en cada momento
- Qué decir (texto completo)
- Código a ejecutar
- Preguntas para los estudiantes
- Checklist pre-clase

**Cuándo usar:**
- Cuando estés preparando la clase
- Como guía durante la clase
- Para no olvidar puntos importantes

**Tamaño:** 10 KB

---

### 2️⃣ **CENTRALIDADES_EXPLICADAS.md** ← **REFERENCIA RÁPIDA**
**Uso:** Resumen ejecutivo de ambas métricas
**Contiene:**
- Definición simple de cada métrica
- Fórmulas en formato legible
- Tabla comparativa
- Ejemplos con nuestro grafo
- Analogías familiares
- Limitaciones y casos de uso
- Código Python

**Cuándo usar:**
- Cuando necesites recordar una fórmula rápidamente
- Para mostrar a estudiantes que preguntan "¿cómo es eso?"
- Como material de estudio para ellos

**Tamaño:** 4.4 KB

---

### 3️⃣ **CENTRALIDADES_VISUAL_ASCII.md** ← **EJEMPLOS VISUALES**
**Uso:** Diagramas y visualizaciones ASCII
**Contiene:**
- Ejemplo 1: Grado alto, intermediación baja (L04)
- Ejemplo 2: Grado bajo, intermediación alta (L05)
- Ejemplo 3: Ambas altas (líder)
- Ejemplo 4: Ambas bajas (periférico)
- Tabla coloreada conceptual (10 nodos)
- Comparación visual: Grado vs Intermediación
- Código Python para visualizar

**Cuándo usar:**
- Cuando un estudiante no entienda por qué L05 es importante
- Para mostrar la diferencia entre métricas
- Cuando necesites diagramas sin herramientas de dibujo

**Tamaño:** 7.7 KB

---

### 4️⃣ **FORMULAS_CENTRALIDADES_IMPRIMIR.txt** ← **PARA PROYECTAR**
**Uso:** Documento con formato limpio para proyectar
**Contiene:**
- Fórmulas grandes y legibles
- Tabla de resultados del grafo
- Cálculos detallados paso a paso
- Visualización de conceptos
- Por qué están "en el centro"
- Código ejecutable

**Cuándo usar:**
- Para proyectar durante la clase
- Para imprimir y entregar a estudiantes
- Cuando necesites formato profesional

**Tamaño:** 12 KB (formato especial, sin markdown)

---

### 5️⃣ **CENTRALIDADES_VISUAL_REFERENCE.md**
**Uso:** Referencia visual adicional (complementario)
**Contiene:**
- Tablas de analogías
- Comparaciones visuales
- Fórmulas derivadas
- Interpretaciones

**Nota:** Este archivo ya existía del trabajo anterior. Es complementario.

**Tamaño:** 18 KB

---

### 6️⃣ **Resolucion_practica.ipynb** (MODIFICADO)
**Ubicación:** 
```
./Unit 5. Machine Learning as an AI Component/5.3 Unsupervised learning/Clase_3/Trabajo_3/
```

**Qué cambió:**
- ✅ Agregadas 4 celdas markdown de EXPLICACIÓN (antes de los cálculos)
  1. Concepto 1: Centralidad de Grado
  2. Concepto 2: Centralidad de Intermediación
  3. Diferencia Clave: Grado vs Intermediación
  4. ¿Qué vamos a calcular?
- ✅ Incluyen fórmulas LaTeX
- ✅ Incluyen ejemplos y tabla
- ✅ Total de celdas: 33 (antes eran 29)

**Celdas de explicación (celdas 24-27):**
Puedes ejecutarlas para mostrar en clase. Son markdown, no necesitan kernel.

**Celdas de cálculo (celdas 29-31):**
Ejecuta estas para mostrar resultados en tiempo real.

---

## 🎓 CÓMO USARLOS EN CLASE

### Opción A: Plan Paso a Paso (RECOMENDADO)
1. Abre `PLAN_CLASE_CENTRALIDADES.md`
2. Sigue el timing (minuto por minuto)
3. Cuando necesites referencia → abre `CENTRALIDADES_EXPLICADAS.md`
4. Cuando necesites visualizar → abre `CENTRALIDADES_VISUAL_ASCII.md`
5. Cuando necesites proyectar → usa `FORMULAS_CENTRALIDADES_IMPRIMIR.txt`
6. Ejecuta celdas 24-31 del notebook en el momento indicado

**Ventaja:** No te pierdes, todo planificado

---

### Opción B: Lectura Previa + Clase
1. Los estudiantes leen `CENTRALIDADES_EXPLICADAS.md` antes
2. Tú abres el notebook en clase
3. Ejecutas celdas 24-31
4. Haces preguntas (están en PLAN_CLASE)
5. Los estudiantes ven código ejecutándose

**Ventaja:** Clase más fluida, menos tiempo explicando teoría

---

### Opción C: Desde el Notebook
1. Abre `Resolucion_practica.ipynb`
2. Ve a la celda 24 (primera de explicación)
3. Ejecuta celdas de teoría (24-27) como lectura
4. Ejecuta celdas de código (29-31) para visualizar
5. Consulta `PLAN_CLASE_CENTRALIDADES.md` si necesitas qué decir

**Ventaja:** Todo integrado en un lugar

---

## 📊 ESTRUCTURA DE CONCEPTOS

```
INICIO
  ↓
¿Qué es Grado? (PLAN minuto 00-05)
  ├─ Leer: CENTRALIDADES_EXPLICADAS.md
  ├─ Fórmula: FORMULAS_CENTRALIDADES_IMPRIMIR.txt
  └─ Código: Resolucion_practica.ipynb celda 24+29
  ↓
¿Qué es Intermediación? (PLAN minuto 05-10)
  ├─ Leer: CENTRALIDADES_EXPLICADAS.md
  ├─ Visualizar: CENTRALIDADES_VISUAL_ASCII.md (Ejemplo 2)
  └─ Código: Resolucion_practica.ipynb celda 25+29
  ↓
¿Cuál es la Diferencia? (PLAN minuto 10-15)
  ├─ Tabla: CENTRALIDADES_EXPLICADAS.md
  ├─ Visualizar: CENTRALIDADES_VISUAL_ASCII.md (Comparación)
  └─ Código: Resolucion_practica.ipynb celda 26
  ↓
Visualización en Vivo (PLAN minuto 15-25)
  ├─ Ejecutar: Resolucion_practica.ipynb celdas 29-31
  ├─ Ver tabla: FORMULAS_CENTRALIDADES_IMPRIMIR.txt
  └─ Señalar: PLAN_CLASE_CENTRALIDADES.md (qué notar)
  ↓
Preguntas y Aplicación (PLAN minuto 25-30)
  └─ Usar preguntas de PLAN_CLASE_CENTRALIDADES.md
  
FIN
```

---

## 🔍 RESPUESTA A LA PREGUNTA ORIGINAL

**Tu pregunta:** "¿Por qué no está ordenado alfabéticamente?"

**La respuesta está en:**
1. **CENTRALIDADES_EXPLICADAS.md** → Sección "Por qué están en el centro"
2. **PLAN_CLASE_CENTRALIDADES.md** → Minuto 10-15
3. **CENTRALIDADES_VISUAL_ASCII.md** → Ejemplo 2 (Grado Bajo, Intermediación Alta)
4. **FORMULAS_CENTRALIDADES_IMPRIMIR.txt** → Sección 5

**Resumen:** 
No es alfabético porque la tabla está ordenada por GRADO descendente (no por nodo).
Los nodos en el "centro" (L05, L06) lo están porque tienen intermediación alta, 
aunque su grado sea bajo. Son puentes críticos.

---

## 💡 CLAVES PARA EXPLICACIÓN

### Concepto 1: Grado
```
"¿Cuántos amigos tienes?"
Fórmula: conexiones / (total_nodos - 1)
Rango: [0, 1]
Escala: LOCAL (solo vecinos)
L04: 4 amigos → 0.4444
```

### Concepto 2: Intermediación
```
"¿Eres un puente entre otros?"
Fórmula: Σ[caminos_por_ti / caminos_totales]
Rango: [0, 1]
Escala: GLOBAL (toda la red)
L05: Muchos pares pasan por ti → 0.5556
```

### Diferencia Clave
```
L04: Grado alto (0.44), intermediación media (0.50)
     → Muchos amigos, pero otros pueden hablar sin ti
     
L05: Grado bajo (0.22), intermediación ALTA (0.56)
     → Pocos amigos, pero ERES IMPRESCINDIBLE
```

---

## ⚙️ REQUISITOS TÉCNICOS

Para ejecutar el notebook:
- Python 3.7+
- NetworkX (cálculos)
- Pandas (tablas)
- Matplotlib (gráficos)
- Jupyter o VS Code con extensión de Jupyter

```bash
pip install networkx pandas matplotlib jupyter
```

---

## 🎯 OBJETIVOS DE APRENDIZAJE

Después de esta lección, los estudiantes deberían:

✅ **Entender** la diferencia entre grado e intermediación

✅ **Poder explicar** por qué un nodo puede tener grado bajo pero intermediación alta

✅ **Saber aplicar** estas métricas a problemas reales (influencia, fraude)

✅ **Poder usar** NetworkX para calcular ambas métricas

✅ **Interpretar** tablas de centralidades correctamente

---

## 🚀 PRÓXIMOS PASOS DESPUÉS DE CLASE

1. Los estudiantes hacen la **Práctica 3** completa (autoencoder + grafo)
2. Calculan centralidades en su propio dataset
3. Escriben interpretaciones en sus notebooks
4. En el video grupal, explican por qué L05 es importante

---

## 📞 PREGUNTAS FRECUENTES

**P: ¿Puedo saltarme algunas celdas?**
R: Sí. Las celdas 24-27 son teóricas (markdown). Puedes leerlas rápido o saltar si ya explicaste verbalmente. Las celdas 29-31 (código) son **obligatorias** para ver resultados.

**P: ¿Cuánto tiempo lleva?**
R: 25-30 minutos si sigues el plan. Puede ser más rápido (15 min) si los estudiantes ya conocen conceptos básicos de grafos.

**P: ¿Qué pasa si no tengo el notebook?**
R: Puedes usar solo `CENTRALIDADES_EXPLICADAS.md` + `CENTRALIDADES_VISUAL_ASCII.md` + `FORMULAS_CENTRALIDADES_IMPRIMIR.txt`. No necesitas código ejecutable para explicar conceptos.

**P: ¿Puedo modificar los archivos?**
R: Sí. Son tu material. Adapta a tu contexto, agrega más ejemplos, cambia el timing según tu clase.

---

## ✅ CHECKLIST PRE-CLASE

- [ ] Leí completo `PLAN_CLASE_CENTRALIDADES.md`
- [ ] Tengo el notebook abierto y verificado
- [ ] Tengo `CENTRALIDADES_EXPLICADAS.md` a mano
- [ ] Tengo `CENTRALIDADES_VISUAL_ASCII.md` a mano
- [ ] Tengo `FORMULAS_CENTRALIDADES_IMPRIMIR.txt` para proyectar
- [ ] Python + NetworkX instalado
- [ ] Probé que las celdas 29-31 ejecutan sin error
- [ ] Memoricé las 5 preguntas del minuto 25-30
- [ ] Reviré el archivo `CENTRALIDADES_VISUAL_REFERENCE.md` como backup

---

## 📝 VERSIÓN Y HISTORIAL

**Versión:** 1.0
**Fecha de creación:** Hoy
**Última actualización:** Hoy
**Estado:** Listo para clase

---

## 🎓 Recomendación Final

**Lo mejor es:**
1. Leer completo este documento (5 minutos)
2. Leer PLAN_CLASE_CENTRALIDADES.md (10 minutos)
3. Ejecutar notebook una vez para familiarizarte (10 minutos)
4. Luego dar la clase con el plan como referencia

**Total:** 25 minutos de preparación para 30 minutos de clase efectiva.

¡Listo para explicar centralidades! 🚀
