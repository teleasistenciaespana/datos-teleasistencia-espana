# Teleasistencia en cifras

Explora las cifras del Imserso de 2024 y 2025 en 17 comunidades autónomas y dos ciudades autónomas.

**Uso local.** Descarga `index.html` desde la opción **Download raw file** y ábrelo en el navegador. Funciona sin instalación ni conexión. Para conservar una copia de la consulta, pulsa **Imprimir o guardar en PDF**.

## Qué cambió en un año

| Indicador | Diciembre de 2024 | Diciembre de 2025 |
|---|---:|---:|
| Personas usuarias | 1.179.932 | 1.262.252 |
| Aparatos | 1.246.121 | 1.556.990 |
| Usuarios por 100 habitantes de 65 años o más | 11,59 | 12,40 |

El saldo nacional fue de 82.320 personas. Cataluña sumó 27.473 y Andalucía, 19.181. La diferencia entre dos cierres incluye tanto altas como bajas. Un hogar puede tener varios equipos.

## Cómo reproducir los cálculos

[Datos en CSV](teleasistencia.csv) · [Script de verificación](verificar.py). Guarda ambos archivos juntos y ejecuta `python3 verificar.py` con Python 3.9 o posterior. El script comprueba territorios, sumas y redondeos sin instalar librerías.

- El CSV usa UTF-8, coma como separador y punto decimal. Excluye la fila **Total nacional** antes de sumar territorios.
- Las dos tablas del Imserso utilizan la misma población de referencia, a 1 de enero de 2025. El índice es 100 × personas usuarias / población de 65 años o más.
- El cambio de índice se calcula antes del redondeo y se expresa en puntos por cada 100 habitantes de ese grupo. La cobertura no mide listas de espera ni la calidad del servicio.

## Procedencia

Origen de los datos: Imserso. *Servicios sociales dirigidos a las personas mayores en España*, apartado de teleasistencia, resumen de la página 11. Cortes de [diciembre de 2024](https://imserso.es/documents/20123/10902543/inf_ssppmmesp2024.pdf/1432577e-5e36-5d7c-83d1-24864192dc99#page=11) y [diciembre de 2025](https://imserso.es/documents/20123/13087997/inf_ssppmmesp2025.pdf/5194f95e-8140-cdd5-0322-dd33f5540cce#page=11). Comparación preparada el 12 de diciembre de 2026. Se han unido las tablas y calculado los cambios. [Condiciones de reutilización](https://imserso.es/web/sede-electronica/conozca-nuestra-sede-electronica/reutilizacion-informacion-publica).

## Más información

[Análisis de la cobertura territorial](https://teleasistenciaespana.es/estudios/teleasistencia-en-espana/) · Equipo de Teleasistencia España

Si detectas un error, indica el apartado, la fecha y una fuente pública que permita comprobarlo. No incluyas datos personales, contratos, direcciones ni información sanitaria en una incidencia pública.
