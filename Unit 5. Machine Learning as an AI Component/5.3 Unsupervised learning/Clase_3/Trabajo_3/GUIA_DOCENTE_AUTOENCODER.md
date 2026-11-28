# 📚 Guía Docente: Autoencoder para Detección de Churn en Conecta Móvil

## 🎯 Objetivo de la Clase

Los estudiantes comprenderán que un autoencoder es un MLPRegressor usado de forma específica: **entrada = salida**. Aprenderán por qué esta arquitectura funciona para detectar anomalías en el comportamiento de clientes.

---

## 📖 Concepto Clave: NO es el modelo, es CÓMO lo usas

### El "Truco" del Autoencoder

```python
# REGRESOR NORMAL (Churn Prediction):
entrada = [minutos, datos, mensajes, ...]    # 6 variables
salida = churn (0 o 1)                      # 1 variable

# AUTOENCODER (Detección de Anomalías):
entrada = [minutos, datos, mensajes, ...]    # 6 variables
salida = [minutos, datos, mensajes, ...]    # 6 VARIABLES DE NUEVO!
                                            # Las MISMAS que la entrada
```

**En otras palabras:** `autoencoder.fit(X_train, X_train)`

Entrada = Salida. Eso es lo que lo hace autoencoder.

---

## 🧠 Cómo Funciona (Paso a Paso)

### Paso 1: Entrenamiento (Aprender lo Normal)

El autoencoder VE 300 clientes normales de Conecta Móvil:
- Cliente A: 120 min, 2.5 GB, 8 msg → Reconstrucción: 120 min, 2.5 GB, 8 msg ✅
- Cliente B: 95 min, 1.8 GB, 5 msg → Reconstrucción: 95 min, 1.8 GB, 5 msg ✅
- Cliente C: 150 min, 4.2 GB, 12 msg → Reconstrucción: 150 min, 4.2 GB, 12 msg ✅

El modelo aprende: "Este es el RANGO NORMAL de consumo de un cliente de Conecta"

### Paso 2: Compresión (Cuello de Botella)

La red neuralal tiene una capa oculta con solo 3 neuronas. Fuerza:
- 6 dimensiones → Comprimir a 3 códigos latentes → Expandir de vuelta a 6

Esto es como si dijeras: "Resume el comportamiento de un cliente en 3 números"

### Paso 3: Lo que sucede con Anomalías

**Cliente Normal (en calibración):**
```
Entrada:    [120, 2.5, 8, 150, 3.0, 10]
Ruta:       Comprimir → Códigos: [0.5, -0.2, 0.8] → Expandir
Salida:     [120, 2.5, 8, 150, 3.0, 10]
Error:      ≈ 0.001  (muy pequeño) ✅
```

**Cliente ANÓMALO (en prueba):**
```
Entrada:    [15, 0.0, 0, 5, 0.0, 0]  ← Cambio radical!
Ruta:       Comprimir → Códigos: [?, ?, ?] → Expandir
Salida:     [85, 1.5, 4, 120, 1.8, 7]  ← No logró reconstruir bien
Error:      ≈ 0.45  (MUY GRANDE) ⚠️
                     ^ ALERTA: Comportamiento anómalo
```

**¿Por qué el error es grande?** Porque el modelo nunca vio este patrón durante el entrenamiento. La compresión a 3 dimensiones no sabe cómo codificar "cliente que casi no usa nada".

---

## 🎯 Aplicado a Conecta Móvil

### El Problema Real

Un cliente que VA A CANCELAR típicamente:
1. Semanas 1-2: Uso normal (120 min, 2.5 GB)
2. Semana 3: Empieza a reducir (80 min, 1.5 GB)
3. Semana 4: Reduce drásticamente (10 min, 0 GB) ← **ALERTA**
4. Semana 5: Cancela

El autoencoder detecta la **Semana 4** (cambio drástico) ANTES de la cancelación.

### Por qué es Mejor que un Modelo Supervisado Tradicional

| Aspecto | Modelo Supervisado | Autoencoder |
|---------|-------------------|------------|
| Entrada | Features del cliente | Features del cliente |
| Etiqueta necesaria | "Canceló" (sí/no) | NO necesita etiqueta |
| Qué detecta | Patrón específico de churn | Cualquier anomalía |
| Anticipación | ¿Cuándo cancela? | ¿Cuándo cambia drásticamente? |
| Datos necesarios | 300 casos etiquetados (caro) | 300 historiales (barato) |

---

## 💻 Código: Qué Significa Cada Paso

### Paso 1: Crear el Autoencoder

```python
autoencoder = MLPRegressor(
    hidden_layer_sizes=(3,),  # Una capa oculta con 3 neuronas
    activation='tanh',         # Función de activación
    random_state=42            # Reproducibilidad
)
```

**En palabras simples:**
- `hidden_layer_sizes=(3,)`: Fuerza a comprimir a solo 3 dimensiones
- `activation='tanh'`: Mantiene números entre -1 y 1 (evita explosiones)
- `random_state=42`: Para que todos los estudiantes obtengan el mismo resultado

### Paso 2: Entrenar (Entrada = Salida)

```python
autoencoder.fit(X_train, X_train)
#              entrada →  ← MISMOS datos como salida
```

**Qué ocurre internamente:**
1. Red recibe [120, 2.5, 8, 150, 3.0, 10]
2. Comprime a 3 neuronas: [0.5, -0.2, 0.8]
3. Expande de vuelta: [119.8, 2.51, 8.02, 150.1, 2.99, 10.05]
4. Compara: Error pequeño ✅
5. Aprende a comprimir mejor

Esto se repite 1000 iteraciones hasta que la red es "experta" en comprimir datos normales.

### Paso 3: Usar para Detectar Anomalías

```python
# Reconstruir datos de prueba
X_test_reconstructed = autoencoder.predict(X_test)

# Calcular error de reconstrucción
error = X_test - X_test_reconstructed
mse = (error ** 2).mean(axis=1)  # MSE por cliente

# Definir umbral en percentil 95
umbral = np.percentile(mse_calibration, 95)

# Alertar si error > umbral
alertas = mse > umbral
```

**Traducción:**
- `predict()`: El autoencoder intenta reconstruir cada cliente
- `error`: Qué tan lejos está la reconstrucción
- `mse`: "Error cuadrático medio" - penaliza errores grandes
- `percentil 95`: "El 95% de clientes normales están por debajo de este error"
- `alertas`: "El 5% superior (más anómalo) genera alerta"

---

## 📊 Comparación: Autoencoder vs PCA

Ambos comprimen a 3 dimensiones, pero:

| Aspecto | Autoencoder | PCA |
|---------|------------|-----|
| Tipo | No lineal (neurona sigmoidea) | Lineal (proyección) |
| Flexibilidad | Muy flexible (aprender patrones complejos) | Rígida (solo proyección) |
| Tiempo | Más lento (entrena con backprop) | Rápido (álgebra lineal) |
| Interpretabilidad | Caja negra | Componentes principales claros |
| En simulación | 🎯 Mejor detección | Comparación válida |

---

## ✅ Checklist para la Clase

### Antes de Comenzar

- [ ] Notebook cargado y probado
- [ ] Datos sintéticos listos
- [ ] Revisar output esperado (números)
- [ ] Preparar ejemplos visuales (boxplots)

### Durante la Explicación

- [ ] Mostrar diagrama ASCII de autoencoder (en notebook)
- [ ] Explicar el "truco": entrada = salida
- [ ] Hacer que un estudiante nombre los pasos: 1) Crear, 2) Entrenar, 3) Reconstruir, 4) Calcular error
- [ ] Ejecutar celda de entrenamiento y mostrar loss final
- [ ] Comparar outputs: "¿El error es mayor en clientes anómalos?"
- [ ] Mostrar matriz de confusión (TP, FP, TN, FN)
- [ ] Preguntar: "¿Qué significa un falso positivo para Conecta?"

### Después de la Clase

- [ ] Estudiantes pueden explicar entrada=salida
- [ ] Entienden por qué el error es pequeño en normales, grande en anómalos
- [ ] Pueden comparar AE vs PCA
- [ ] Saben la diferencia entre validación simulada y real

---

## 🎓 Preguntas Esperadas (Respuestas)

**P: ¿Es complicado un autoencoder?**
R: No. Es solo un regresor normal pero donde predice los MISMOS datos que recibe.

**P: ¿Por qué 3 neuronas en la capa oculta?**
R: Arbitrario. Podría ser 2, 4 o 5. El "3" es suficiente para comprimir 6 variables.

**P: ¿Cómo sabe cuándo está "bien entrenado"?**
R: Cuando el error de reconstrucción es pequeño en clientes normales y grande en anómalos.

**P: ¿Se puede usar sin simulación?**
R: Sí. Necesitas histórico de consumo de clientes que se quedaron (normal) y detectar cuándo cambian.

**P: ¿Es mejor que un modelo supervisado?**
R: Depende. No necesita etiquetas, pero tampoco apunta a "churn" específicamente. Detecta "cambio anómalo".

**P: ¿Cuánto tiempo toma entrenar en datos reales?**
R: Segundos en 2.8M clientes si lo paralelizas. Minutos si lo haces secuencial.

---

## 📍 Referencias en el Notebook

| Concepto | Dónde Buscar |
|----------|------------|
| Diagrama de autoencoder | Celda 4: "¿Qué es un Autoencoder?" |
| Código comentado | Celda 15: "Paso 3.1-3.3" |
| Evaluación paso a paso | Celda 16: "Paso 4.1-4.10" |
| Matrices de confusión | Celda 19: "Paso 4.9-4.10" |
| Comparación AE vs PCA | Celda 17: "Comparación" |
| Grafos (complemento) | Celdas 24-27 |

---

## 🚀 Variaciones para Profundizar

**Si estudiantes preguntan:**

1. **"¿Y si cambio el número de neuronas en la capa oculta?"**
   - Instructor modifica `hidden_layer_sizes=(5,)` y ejecuta de nuevo
   - Observan cómo cambia el error y la detección

2. **"¿Qué pasa si no normalizo los datos?"**
   - Comenta línea `scaler.fit(X_train)` y ejecuta
   - Verán que converge mejor (porque StandardScaler ayuda)

3. **"¿Cómo sería en datos reales de Conecta?"**
   - Muestra Paso 5 (Reflexión): Qué variables faltarían
   - Hora exacta del cambio, histórico temporal, etc.

---

## 💡 Resumen para Estudiantes

**Lo que aprenderán hoy:**

✅ Un autoencoder NO es un modelo nuevo. Es un MLPRegressor donde entrada = salida.

✅ Funciona porque comprime a 3 dimensiones, forzando al modelo a aprender el patrón "normal".

✅ Cuando los datos son anómalos, el error de reconstrucción es alto.

✅ Usar percentil 95 en calibración evita falsos positivos en prueba.

✅ Comparar con PCA: más simple, pero menos flexible.

✅ La simulación muestra el concepto. En producción, harían falta más datos y validación.

---

**¡Listo para enseñar!** 🎓
