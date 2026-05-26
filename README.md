# AquaLimpia S.A. - Proyecto de Ciencia de Datos

## Objetivo

Analizar el desempeño de plantas de tratamiento de aguas residuales para identificar patrones de incumplimiento normativo y apoyar la toma de decisiones operacionales y ambientales.

---

## Contenido del proyecto

### Dataset
Archivo Excel con información operacional y ambiental de distintas plantas de tratamiento.

### Notebook principal
Contiene:
- carga de datos
- limpieza
- análisis exploratorio
- cálculo de KPIs
- análisis estadístico
- generación de gráficos
- exportación de reportes

Ruta:
```bash
notebooks/analisis_agua.ipynb
```

### Scripts reutilizables
Funciones modulares utilizadas en el análisis.

Ruta:
```bash
scripts/metricas.py
```

### Outputs generados
- reporte_operaciones.csv
- reporte_ambiental.csv
- resultados.joblib

Ruta:
```bash
outputs/
```

### Visualizaciones
Gráficos generados durante el análisis.

Ruta:
```bash
docs/
```

---

## Librerías utilizadas

- pandas
- numpy
- matplotlib
- scipy
- joblib

---

## Flujo de trabajo reproducible

1. Carga de datos.
2. Limpieza y validación.
3. Cálculo de eficiencia de remoción.
4. Análisis estadístico.
5. Generación de reportes.
6. Visualización de resultados.
7. Exportación de outputs.

---

## Resultados principales

- Eficiencia promedio de remoción cercana al 87%.
- No se detectaron valores nulos ni registros duplicados.
- Se identificaron diferencias de desempeño entre plantas.
- Se generaron reportes para áreas operacionales y ambientales.

---

## Autor

Nelson Arriagada R.
Proyecto desarrollado para la asignatura de Ciencia de Datos.