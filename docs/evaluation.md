# Evaluación

## Conjunto golden

Se ejecutó una muestra sintética de 10 solicitudes con etiquetas esperadas para
categoría, prioridad y sentimiento. La corrida documentada se realizó el
2026-07-17.

| Métrica | Resultado |
|---|---:|
| Categoría | 90% |
| Prioridad | 70% |
| Sentimiento | 70% |
| Latencia media | ~3.4 s |
| Tokens totales | 15,861 |

## Lectura de resultados

La taxonomía de categoría fue la señal más estable. Prioridad y sentimiento
requieren más ejemplos y calibración. Un registro no produjo clasificación en
la corrida, lo que evidencia por qué los fallos deben conservarse y no
convertirse silenciosamente en éxito.

## Qué se mide además

- Validez del esquema.
- Motivos de revisión humana.
- Proveedor/modelo efectivo.
- Tokens y latencia.
- Cache hits y llamadas evitadas.
- Comportamiento adversarial y fallos de proveedor.

## Limitaciones estadísticas

Diez registros no permiten estimar desempeño poblacional ni sesgos. Para una
decisión productiva harían falta un corpus representativo, particiones
versionadas, revisión humana ciega, intervalos de confianza y monitoreo de
drift.
