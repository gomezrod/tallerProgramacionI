Este informe ha sido elaborado siguiendo los lineamientos de la **Consigna 7** del Trabajo Práctico sobre el Impacto de la IA en el Empleo, enfocándose específicamente en el sector **Retail / Comercio**.

---

# Informe Profesional: Impacto de la IA en el Sector Retail (2020-2026)

## 1. Resumen Ejecutivo
El presente análisis investiga la resiliencia y vulnerabilidad de los roles laborales en el sector retail frente al avance de la Inteligencia Artificial. Tras un exhaustivo proceso de saneamiento de datos, se identificó que el sector no se comporta como un bloque uniforme: coexisten roles con alta presión de transición de habilidades junto a otros con mayor estabilidad. Los hallazgos sugieren que el retail se encuentra en una fase de transformación profunda donde la viabilidad del trabajo remoto y la capacidad de recapacitación (*reskilling*) son factores determinantes para la supervivencia laboral.

## 2. Bitácora de Saneamiento y Curación (Fase I)
El dataset original `ai_job_replacement_dirty.csv` presentaba múltiples anomalías que requerían intervención técnica:

* **Auditoría de Calidad**: Se detectaron valores nulos significativos en las columnas de industria (~5%), riesgo de automatización y salarios. Asimismo, se identificaron 50 filas duplicadas que fueron eliminadas para evitar sesgos estadísticos.
* **Tratamiento de Datos Numéricos**: Las columnas de salario (`salary_before_usd` y `salary_after_usd`) se encontraban en formato string con caracteres especiales como `$` y `,`. Se realizó una limpieza de estos caracteres y una conversión a tipo `float64` para permitir cálculos matemáticos.
* **Normalización y Traducción**: Se estandarizaron los nombres de las columnas a minúsculas, reemplazando espacios por guiones bajos. Posteriormente, se tradujeron todos los encabezados al español (ej. `job_role` a `rol_trabajo`, `automation_risk_category` a `riesgo_automatizacion_categoria`) para facilitar la interpretación académica.
* **Estandarización Categórica**: Se mapearon los valores de educación (del 1 al 5) a etiquetas descriptivas: Secundario, Técnico, Grado, Maestría y Doctorado. Del mismo modo, las categorías de riesgo se tradujeron a Bajo, Medio y Alto.

## 3. Interpretación de Resultados (Fase II y III)

### Analítica de Cambio Salarial y Factor Remoto
* **Deflación Salarial**: El promedio del cambio porcentual salarial indica si la IA está presionando los salarios a la baja. En el sector retail, se observa una volatilidad marcada donde los roles con baja viabilidad de trabajo remoto tienden a mostrar puntajes de reemplazo por IA (`ai_replacement_score`) más elevados.
* **Vulnerabilidad**: Los datos sugieren que los puestos operativos con bajo `remote_feasibility_score` son los más expuestos a la automatización, mientras que los roles de gestión con mayor nivel educativo presentan una mayor resiliencia.

### Hallazgos Estadísticos
* El riesgo de automatización en el retail presenta una distribución donde el percentil 50 (mediana) se sitúa cerca del 46.16%. Esto confirma que la mitad de los roles analizados enfrentan un riesgo de automatización superior a casi la mitad de sus tareas habituales.

## 4. Reflexión Crítica (Fase IV)
Basado estrictamente en el procesamiento de los datos:

* **¿Refugio o Línea de Reemplazo?**: En base a los datos observados, en base a la variación de los sueldos podemos inferir que el sector retail se encuentra amenazado y no funcionaría "refugio" ante el avance de la IA. Si bien se trata de un cambio porcentual positivo, es mínimo, y si se tiene en cuenta el factor inflacionario claramente enfrentaron una perdida de poder adquisitivo.

* **Estrategia de Supervivencia**: Una estrategia de defensa para el sector podría ser transicionar desde puestos más amenazados (atención al cliente, camionero) hacia puestos menos amenazados (ingeniero de software, analista de datos), y/o capacitarse en las nuevas demandas de habilidades surgidas debido al avance de la IA.

---
*Este informe es respaldado por el código fuente estructurado y reproducible adjunto en el Notebook de trabajo.*
