# Bitácora de desarrollo

Registro del avance del prototipo, relacionado con las actividades del cronograma del perfil (Tabla 1).

Las entradas usan la numeración del cronograma vigente del perfil. Los capítulos de la tesis que se mencionan corresponden a la estructura del momento de cada entrada, ya que hoy el desarrollo del prototipo se presenta en el Capítulo 4.

## 07/11/2026: Revisión de la documentación de las herramientas HTR

- **Actividad del cronograma:** Objetivo 1, actividad 3, "Revisión de la documentación de las herramientas HTR candidatas" (planificada del 18/10/2026 al 31/10/2026).
- **Qué se hizo:** Se revisó la documentación oficial de Tesseract, PaddleOCR, TrOCR, Google Cloud Vision y Azure AI Vision, elaborando además la tabla de características de cada herramienta del Capítulo 3.
- **Decisiones:** Tesseract se mantiene como línea base, aunque no cuenta con un modelo para escritura a mano. TrOCR requiere segmentar las líneas antes de reconocerlas, ya que no las detecta por sí mismo. Los servicios en la nube se usarían dentro de su cantidad gratuita de solicitudes.
- **Commits:** Ninguno, actividad documental.
- **Pendiente:** Preparar la estructura del proyecto para la prueba piloto.

## 07/11/2026: Estructura inicial del proyecto

- **Actividad del cronograma:** Objetivo 1, actividad 4, "Prueba piloto con 39 imágenes del conjunto de datos de Islam et al. (2024), junto con al menos 20 programas en Java escritos a mano por el autor" (planificada del 18/10/2026 al 31/10/2026), como preparación de la estructura común para comparar las herramientas.
- **Qué se hizo:** Se creó el repositorio y se organizó el proyecto en carpetas según los componentes transcriptor, corrector y evaluador, más la interfaz.
- **Decisiones:** Las credenciales de los servicios en la nube y las imágenes de los estudiantes se excluyen del repositorio por seguridad y privacidad.
- **Commits:** `chore: estructura inicial del proyecto`, `docs: agrega bitacora de desarrollo`, `docs: completa readme, variables de desarrollo necesarias y bitacora`
- **Pendiente:** Modelos de datos y contrato base de los motores HTR.

## 07/11/2026: Modelos de datos y contrato de los motores

- **Actividad del cronograma:** Objetivo 1, actividad 4, "Prueba piloto con 39 imágenes del conjunto de datos de Islam et al. (2024), junto con al menos 20 programas en Java escritos a mano por el autor" (planificada del 18/10/2026 al 31/10/2026), como preparación de la estructura común para comparar las herramientas.
- **Qué se hizo:** Se definieron las clases Linea y Resultado, que representan la salida de cualquier herramienta HTR, junto con la clase abstracta MotorHTR, que todos los motores deben cumplir.
- **Decisiones:** Se guarda la posición horizontal de cada línea para poder reconstruir la indentación más adelante. Se aplicó el patrón Estrategia para que todas las herramientas sean intercambiables y se puedan comparar en igualdad de condiciones.
- **Commits:** `feat: agrega modelos de linea y resultado`, `feat: agrega contrato base de los motores HTR`, `test: agrega pruebas de los modelos y del contrato base`
- **Pendiente:** Motor Tesseract como línea base.

## 07/11/2026: Motor Tesseract

- **Actividad del cronograma:** Objetivo 1, actividad 4, "Prueba piloto con 39 imágenes del conjunto de datos de Islam et al. (2024), junto con al menos 20 programas en Java escritos a mano por el autor" (planificada del 18/10/2026 al 31/10/2026).
- **Qué se hizo:** Se integró Tesseract como primer motor, que reconoce una imagen y agrupa las palabras en líneas con su posición y su confianza.
- **Decisiones:** Tesseract se usa como línea base de la prueba piloto. Se guarda la posición horizontal de cada línea, ya que el texto reconocido pierde la indentación del código.
- **Commits:** `feat: agrega motor Tesseract como linea base`, `test: agrega prueba de agrupacion de lineas de Tesseract`, `fix: quitar impresion de depuracion del motor tesseract`
- **Pendiente:** Script para probar el reconocimiento de una imagen.

## 07/11/2026: Script de prueba

- **Actividad del cronograma:** Objetivo 1, actividad 4, "Prueba piloto con 39 imágenes del conjunto de datos de Islam et al. (2024), junto con al menos 20 programas en Java escritos a mano por el autor" (planificada del 18/10/2026 al 31/10/2026).
- **Qué se hizo:** Se creó el script ejecucion_prueba.py, que reconoce una imagen y muestra el texto obtenido, la posición de cada línea y el tiempo empleado.
- **Decisiones:** El script recibe la ruta de la imagen desde la terminal y avisa si la imagen no existe, para facilitar las pruebas manuales.
- **Commits:** `feat: agrega script para probar el reconocimiento de una imagen`
- **Pendiente:** Probar el motor con imágenes reales.

## 07/11/2026: Primera prueba con imágenes reales

- **Actividad del cronograma:** Objetivo 1, actividad 4, "Prueba piloto con 39 imágenes del conjunto de datos de Islam et al. (2024), junto con al menos 20 programas en Java escritos a mano por el autor" (planificada del 18/10/2026 al 31/10/2026).
- **Qué se hizo:** Se probó el motor Tesseract con dos imágenes de código manuscrito escritas sobre papel cuadriculado, una en Python y otra en Java, primero en su versión original y luego sin la cuadrícula.
- **Decisiones:** Tesseract confunde las líneas de la cuadrícula con caracteres y no logra separar las líneas de código. Al conservar solo la tinta y eliminar la cuadrícula, el reconocimiento mejora notablemente, por lo que se incorporará una etapa de preprocesamiento antes del reconocimiento.
- **Observaciones:** Con las imágenes limpias, Tesseract obtiene el mismo número de líneas que el código escrito, pero confunde caracteres parecidos, como el 0 con la O y el 1 con una barra vertical, además de palabras reservadas, como range reconocida como mange y print como priot. La posición horizontal de la línea indentada es claramente mayor, 145 frente a valores entre 45 y 54 en Python, mientras que en Java es de 294 frente a valores entre 91 y 125, lo que permitirá reconstruir la indentación. En Java se pierden más símbolos, como los punto y coma y la llave de cierre.
- **Commits:** Ninguno, prueba manual.
- **Pendiente:** Registro de motores, servicio del transcriptor y preprocesamiento de las imágenes.

## 07/11/2026: Análisis de requerimientos

- **Actividad del cronograma:** Etapa de análisis del ciclo en cascada, previa al diseño de la arquitectura del Objetivo 2.
- **Qué se hizo:** Se identificaron 12 requerimientos funcionales y 7 no funcionales del prototipo, documentados en el Capítulo 3.
- **Decisiones:** Los requerimientos se redactaron según la norma ISO/IEC/IEEE 29148 y los no funcionales se clasificaron según las características de calidad de la norma ISO/IEC 25010.
- **Commits:** Ninguno, actividad documental.
- **Pendiente:** Registro de motores y servicio del transcriptor.

## 07/11/2026: Registro de motores y servicio del transcriptor

- **Actividad del cronograma:** Objetivo 1, actividad 4, "Prueba piloto con 39 imágenes del conjunto de datos de Islam et al. (2024), junto con al menos 20 programas en Java escritos a mano por el autor" (planificada del 18/10/2026 al 31/10/2026), como preparación para ejecutar todas las herramientas desde un mismo punto.
- **Qué se hizo:** Se creó un registro con los motores HTR disponibles y un servicio que recibe una imagen y el nombre del motor, revisa que ambos sean válidos y devuelve el resultado del reconocimiento.
- **Decisiones:** Se aplicó el patrón Fachada para que la interfaz y el script de la prueba piloto usen un solo punto de entrada, sin depender de cada motor. Para agregar una herramienta nueva solo se registra su clase. Las pruebas usan motores simulados para no depender de las herramientas instaladas.
- **Commits:** `feat: agrega registro de motores HTR`, `feat: agrega servicio del transcriptor`, `test: agrega pruebas del servicio del transcriptor`
- **Pendiente:** Preprocesamiento de las imágenes para eliminar la cuadrícula.

## 08/11/2026: Preprocesamiento de las imágenes

- **Actividad del cronograma:** Objetivo 1, actividad 4, "Prueba piloto con 39 imágenes del conjunto de datos de Islam et al. (2024), junto con al menos 20 programas en Java escritos a mano por el autor" (planificada del 18/10/2026 al 31/10/2026), junto con el Objetivo 2, actividad 2, "Programación de la lógica de preprocesamiento y segmentación de las imágenes" (planificada del 01/11/2026 al 06/12/2026).
- **Qué se hizo:** Se implementó la etapa de preprocesamiento, que binariza la imagen conservando la tinta negra y azul, elimina la cuadrícula del papel y reduce el ruido con un filtro de mediana. El servicio del transcriptor aplica esta etapa antes de entregar la imagen a cualquier motor.
- **Decisiones:** Un píxel se considera tinta si su nivel de gris es menor a 110, o si su componente azul supera al rojo en más de 35 con un gris menor a 160. El preprocesamiento puede desactivarse para comparar los resultados con y sin limpieza en la prueba piloto.
- **Observaciones:** Con las fotos originales en papel cuadriculado, la limpieza automática produjo el mismo resultado que la limpieza manual, con las mismas posiciones de línea. En Python, la palabra range fue reconocida correctamente, aunque el cero se reconoció como © y la i como ji.
- **Commits:** `feat: agrega libreria para preprocesamiento para eliminar la cuadricula`, `test: agrega pruebas del preprocesamiento`, `feat: aplica el preprocesamiento en el servicio del transcriptor`, `feat: permite elegir el motor y guardar la imagen limpia en el script`
- **Pendiente:** Métricas CER y WER para la prueba piloto.

## 08/11/2026: Métricas CER y WER

- **Actividad del cronograma:** Objetivo 1, actividad 4, "Prueba piloto con 39 imágenes del conjunto de datos de Islam et al. (2024), junto con al menos 20 programas en Java escritos a mano por el autor" (planificada del 18/10/2026 al 31/10/2026), como preparación para comparar las herramientas.
- **Qué se hizo:** Se implementó la distancia de Levenshtein y, a partir de ella, la tasa de error de caracteres (CER) y la tasa de error de palabras (WER), según las fórmulas del Capítulo 2.
- **Decisiones:** La distancia recibe secuencias, por lo que la misma función compara caracteres para el CER y palabras para el WER. Se ubicó en el componente evaluador para reutilizarla en el Objetivo 4. Si la referencia está vacía se lanza un error, para no dividir entre cero.
- **Observaciones:** Con la imagen de Python sin cuadrícula se obtuvo un CER de 0.26 y un WER de 0.91. El WER es mucho mayor porque una palabra cuenta como error aunque tenga un solo carácter distinto.
- **Commits:** `feat: agrega calculo de distancia de Levenshtein, CER y WER`, `test: agrega pruebas de las metricas`, `fix: Ajuste de metrica en evaluador`
- **Pendiente:** Motor PaddleOCR.

## 08/11/2026: Motor PaddleOCR

- **Actividad del cronograma:** Objetivo 1, actividad 4, "Prueba piloto con 39 imágenes del conjunto de datos de Islam et al. (2024), junto con al menos 20 programas en Java escritos a mano por el autor" (planificada del 18/10/2026 al 31/10/2026).
- **Qué se hizo:** Se integró PaddleOCR como segundo motor, registrándolo sin modificar el servicio. Como PaddleOCR detecta fragmentos de texto, se agrupan los que están a la misma altura para formar líneas completas de código.
- **Decisiones:** El modelo se carga una sola vez y se reutiliza, mientras que el tiempo de reconocimiento se mide sin incluir esa carga. La confianza se convierte a la escala de 0 a 100 para compararla con Tesseract.
- **Problemas:** PaddlePaddle 3.3.1 falla en Windows sin tarjeta gráfica con el error `ConvertPirAttribute2RuntimeAttribute not support`, causado por la biblioteca de aceleración oneDNN. Se resolvió desactivándola con `enable_mkldnn=False`.
- **Observaciones:** Se usó el modelo PP-OCRv6 medium, la versión por defecto de PaddleOCR 3.7.0. Reconoció mucho mejor que Tesseract, sobre todo en Java. Los errores más frecuentes fueron suma como soma, el 5 como s, el 0 como O y println como printin, mientras que la llave de cierre se detectó sin texto. La indentación se conservó en ambas imágenes. Sin oneDNN, el reconocimiento tardó entre 17 y 35 segundos por imagen.
- **Commits:** `feat: agrega motor PaddleOCR`, `feat: registra el motor PaddleOCR`, `test: agrega prueba de agrupacion de lineas de PaddleOCR`, `fix: excluye la carga del modelo del tiempo de Paddle`
- **Pendiente:** Motor TrOCR con segmentación de líneas.

## 11/11/2026: Exclusión de Google Cloud Vision

- **Actividad del cronograma:** Objetivo 1, actividad 4, "Prueba piloto con 39 imágenes del conjunto de datos de Islam et al. (2024), junto con al menos 20 programas en Java escritos a mano por el autor" (planificada del 18/10/2026 al 31/10/2026).
- **Qué se hizo:** Se intentó activar la prueba gratuita de Google Cloud para usar Cloud Vision.
- **Problemas:** Para cuentas registradas en Bolivia, Google Cloud exige un prepago de 30 USD antes de activar la prueba gratuita y sus créditos.
- **Decisiones:** Google Cloud Vision no se incluye en la prueba piloto por no cumplir el criterio de disponibilidad. Se conserva una captura del aviso como evidencia.
- **Commits:** Ninguno, actividad de configuración.
- **Pendiente:** Cuenta de Azure AI Vision.

## 11/11/2026: Exclusión de Azure AI Vision

- **Actividad del cronograma:** Objetivo 1, actividad 4, "Prueba piloto con 39 imágenes del conjunto de datos de Islam et al. (2024), junto con al menos 20 programas en Java escritos a mano por el autor" (planificada del 18/10/2026 al 31/10/2026).
- **Qué se hizo:** Se intentó activar Azure AI Vision mediante Azure for Students y mediante una cuenta gratuita.
- **Problemas:** Azure for Students no reconoció el dominio del correo institucional de la UMSS. La verificación académica manual tampoco fue posible, porque la Universidad Mayor de San Simón no figura en la lista de instituciones de Microsoft y el formulario no permite ingresarla. Al intentar crear una cuenta gratuita, Microsoft bloqueó el acceso por no poder validar la cuenta.
- **Decisiones:** Azure AI Vision no se incluye en la prueba piloto por no cumplir el criterio de disponibilidad. Con la exclusión de ambos servicios en la nube, la piloto se realiza con Tesseract como línea base, PaddleOCR y TrOCR, todas de código abierto. Gracias al registro de motores, un servicio en la nube puede integrarse más adelante si se obtiene acceso. Se conservan capturas de los mensajes como evidencia.
- **Commits:** `docs: registra la exclusion de Google Cloud Vision y Azure AI Vision`
- **Pendiente:** Motor TrOCR con segmentación de líneas.

## 11/11/2026 - 12/11/2026: Motor TrOCR y segmentación de líneas

- **Actividad del cronograma:** Objetivo 1, actividad 4, "Prueba piloto con 39 imágenes del conjunto de datos de Islam et al. (2024), junto con al menos 20 programas en Java escritos a mano por el autor" (planificada del 18/10/2026 al 31/10/2026).
- **Qué se hizo:** Se integró TrOCR con el modelo microsoft/trocr-base-handwritten, ajustado con IAM. Como TrOCR solo reconoce una línea por imagen, se implementó una segmentación de líneas por proyección horizontal, que cuenta la tinta de cada fila de píxeles.
- **Problemas:**
  - La primera descarga del modelo, de 1.33 GB, falló por falta de espacio en el disco y se liberó espacio.
  - En Python, las dos primeras líneas quedaron unidas. Al imprimir la tinta por fila se observó que entre ellas no había una fila vacía, sino un valle de alrededor de 11 píxeles por fila, debido a un trazo que cruzaba de una línea a otra.
  - Un primer umbral relativo a toda la imagen separó esas líneas, pero eliminó en Java la línea con la llave de cierre, por tener muy poca tinta.
  - En Java, los pedazos de la llave de apertura, las colas de los punto y coma y los puntos de la i aparecían como líneas sueltas. Al ser muchos, la mediana de alturas quedaba en el tamaño de un pedazo y no de una línea.
- **Decisiones:**
  - Los bloques de tinta se buscan con un umbral mínimo de 2 píxeles por fila, para no perder ningún trazo, mientras que cada bloque se divide donde su tinta baja del 10% de su propia fila más llena.
  - La altura típica de una línea se calcula con la mediana de las partes que miden al menos el 30% de la más alta.
  - Las partes menores al 30% de esa altura se consideran pedazos y se unen con la línea más cercana, arriba o abajo, si están a menos de media altura típica.
  - Todas las reglas son relativas, para adaptarse al tamaño de la letra de cada imagen. Cada caso quedó cubierto con una prueba unitaria.
- **Observaciones:** Con la segmentación final se obtuvieron 4 líneas en Python y 5 en Java, con la indentación conservada. Al recibir una sola línea por imagen, TrOCR mejoró, por ejemplo range pasó de reconocerse como France a reconocerse correctamente. Aun así, TrOCR tiende a convertir el código en palabras inglesas y confunde los símbolos, como la llave de cierre reconocida como 3 y println como print in. El tiempo fue de 10 segundos en Python y 15 en Java.
- **Commits:** `feat: agrega segmentacion de lineas por proyeccion horizontal`, `test: agrega pruebas de la segmentacion de lineas`, `feat: agrega motor TrOCR`, `feat: registra el motor TrOCR`, `refactor: segmentacion final, pruebas y ajustes de estilo con ruff`
- **Pendiente:** Documentar la implementación del transcriptor en el Capítulo 3.

## 11/11/2026 - 15/11/2026: Estilo y legibilidad del código

- **Actividad del cronograma:** Objetivo 2, actividad 3, "Programación de la lógica de transcripción" (planificada del 01/11/2026 al 06/12/2026).
- **Qué se hizo:** Se reescribió el motor PaddleOCR con estructuras básicas y funciones pequeñas con nombre, además de aplicar la guía de estilo PEP 8 a todo el proyecto con la herramienta Ruff, tanto en el formato como en el orden de los imports.
- **Decisiones:** Se prioriza la legibilidad sobre la brevedad, para que cada función pueda explicarse línea por línea. Se quitaron las anotaciones de tipo en los valores de retorno. Los imports que solo comprueban si una biblioteca está instalada se marcan con `# noqa: F401`, porque son intencionales.
- **Commits:** `fix: ajuste de codigo`, `style: corrige comentarios y formato segun PEP 8`, `style: aplica formato PEP 8 con ruff`, `refactor: segmentacion final, pruebas y ajustes de estilo con ruff`
- **Pendiente:** Configuración de Ruff y script de las figuras del Capítulo 3.

## 12/11/2026: Documentación de la implementación del transcriptor

- **Actividad del cronograma:** Objetivo 2, actividad 3, "Programación de la lógica de transcripción" (planificada del 01/11/2026 al 06/12/2026).
- **Qué se hizo:** Se documentó en el Capítulo 3 la implementación del componente transcriptor, con el preprocesamiento, la integración de las herramientas y la segmentación de líneas, agregando además la exclusión de los servicios en la nube a la prueba piloto.
- **Decisiones:** Se definieron las condiciones de captura de las imágenes, de frente, con iluminación uniforme, tinta negra o azul y una sola hoja por imagen, ya que el proyecto trata sobre el reconocimiento del código y no sobre el tratamiento de imágenes. Por ello no se implementa la corrección de inclinación, mientras que estas mismas condiciones se aplicarán en la captura de la muestra.
- **Commits:** Ninguno, actividad documental.
- **Pendiente:** Imágenes y referencias de la prueba piloto.

## 15/11/2026: Script de figuras y uniformidad del código

- **Actividad del cronograma:** Objetivo 2, actividad 3, "Programación de la lógica de transcripción" (planificada del 01/11/2026 al 06/12/2026).
- **Qué se hizo:** Se creó el script figuras.py, que genera las Figuras 3 y 4 del Capítulo 3 a partir de las imágenes de prueba, usando las mismas funciones de preprocesamiento y segmentación del prototipo. Se agregó la configuración de Ruff al repositorio y se unificó el estilo del código.
- **Decisiones:** Las figuras se generan con código para que puedan reproducirse y verificarse. Las funciones que realizan una acción se nombran con verbos y las que calculan un valor se nombran según el valor que devuelven, por lo que se renombraron cinco funciones. Se quitaron todas las anotaciones de tipo para mantener un mismo criterio en todo el proyecto. Se aceptan las comas finales que agrega Ruff al dividir una expresión en varias líneas.
- **Commits:** `chore: agrega configuracion de ruff`, `feat: agrega script que genera las figuras de la segmentacion`, `refactor: nombra funciones segun su accion y quita anotaciones de tipo`
- **Pendiente:** Resolver el conflicto entre PaddlePaddle y PyTorch.

## 15/11/2026: Conflicto entre PaddlePaddle y PyTorch

- **Actividad del cronograma:** Objetivo 1, actividad 4, "Prueba piloto con 39 imágenes del conjunto de datos de Islam et al. (2024), junto con al menos 20 programas en Java escritos a mano por el autor" (planificada del 18/10/2026 al 31/10/2026).
- **Qué se hizo:** Al volver a ejecutar PaddleOCR después de instalar PyTorch para TrOCR, el motor dejó de funcionar.
- **Problemas:** PaddleOCR carga la biblioteca modelscope, que a su vez carga PyTorch. En Windows, cuando PaddlePaddle se carga primero, PyTorch falla al cargar sus bibliotecas con el error `WinError 127` en `shm.dll`.
- **Decisiones:** Se comprobó que el error solo ocurre cuando PaddlePaddle se carga antes que PyTorch. Se agregó al motor PaddleOCR una función que carga PyTorch primero, si está instalado, antes de cargar PaddlePaddle. Si PyTorch no está instalado, el motor funciona igual. Con el ajuste, PaddleOCR y TrOCR funcionan en el mismo entorno. PaddleOCR reconoció la imagen de Python en 15 segundos y TrOCR en 13.
- **Commits:** `fix: carga torch antes que paddle para evitar conflicto de librerias en Windows`
- **Pendiente:** Imágenes y referencias de la prueba piloto.

## 15/11/2026: Dataset y script de la prueba piloto

- **Actividad del cronograma:** Objetivo 1, actividad 4, "Prueba piloto con 39 imágenes del conjunto de datos de Islam et al. (2024), junto con al menos 20 programas en Java escritos a mano por el autor" (planificada del 18/10/2026 al 31/10/2026).
- **Qué se hizo:** Se buscó un conjunto de datos público de código manuscrito y se encontró el de Islam et al. (2024), con 55 imágenes de código Python escrito por estudiantes, el texto de referencia de cada una y la salida de Google Cloud Vision y Azure. Se eligieron 19 imágenes y se creó el script piloto.py, que ejecuta Tesseract, PaddleOCR y TrOCR sobre cada imagen, sin limpieza y con limpieza, guardando el CER, el WER y el tiempo en un archivo CSV.
- **Decisiones:** Se eligieron solo las imágenes que cumplen las condiciones de captura del prototipo, descartando las hojas rayadas, las fotos giradas o lejanas, las que tienen sombras fuertes o luz de color, además de las que tienen texto impreso al reverso. Una imagen que venía girada según los datos de la cámara se guardó derecha. Antes de calcular las métricas se quitan la indentación y las líneas vacías, porque las herramientas HTR no devuelven la indentación, que la reconstruye después el corrector. Las salidas de Google y Azure del dataset se usan como referencia, ya que esos servicios no pudieron habilitarse. Como el dataset no tiene Java, las imágenes de Java se escribirán a mano.
- **Commits:** `feat: agrega script de la prueba piloto`
- **Pendiente:** Resultados de la prueba piloto e imágenes de Java.

## 15/11/2026 - 16/11/2026: Diseño de la arquitectura con el modelo C4

- **Actividad del cronograma:** Objetivo 2, actividad 1, "Diseño de la arquitectura del prototipo con el modelo C4" (planificada del 01/11/2026 al 06/12/2026).
- **Qué se hizo:** Se elaboró en Miro el modelo C4 del prototipo con sus cuatro niveles. El diagrama de contexto muestra al docente, el prototipo, Tesseract OCR y los repositorios de modelos preentrenados. El diagrama de contenedores separa la aplicación web en Streamlit, la base de datos SQLite y los modelos locales. El diagrama de componentes muestra la interfaz, el servicio de transcripción, los tres motores, el preprocesamiento, la segmentación, el corrector y el evaluador. El diagrama de código corresponde al componente transcriptor.
- **Decisiones:** El diagrama de código se hizo solo para el transcriptor, porque es el único componente programado hasta ahora. Se hará también para el corrector y para el evaluador cuando estén programados. Los módulos de Python sin clases se marcaron con el estereotipo «module», mientras que la herencia de los motores con «extends». El diagrama de código se revisó contra el código del repositorio para que coincidan los nombres, los atributos y los métodos.
- **Commits:** Ninguno, actividad de diseño.
- **Pendiente:** Documentar la arquitectura en el Capítulo 3.

## 16/11/2026: Caída de PaddleOCR con imágenes grandes

- **Actividad del cronograma:** Objetivo 1, actividad 4, "Prueba piloto con 39 imágenes del conjunto de datos de Islam et al. (2024), junto con al menos 20 programas en Java escritos a mano por el autor" (planificada del 18/10/2026 al 31/10/2026).
- **Qué se hizo:** Al ejecutar la prueba piloto, el programa se cerró sin mostrar ningún error al reconocer con PaddleOCR la imagen limpia de py-04, que mide 3024 x 4032 píxeles. Se perdieron los resultados, porque el script guardaba el archivo CSV recién al final.
- **Problemas:** El código de salida fue -1073741819, que corresponde a un error de acceso a memoria dentro de PaddlePaddle. Al ejecutar la misma imagen por separado sí funcionó, pero tardó 759 segundos, muy por encima del límite de 60 segundos del requerimiento RNF01.
- **Decisiones:** Se agregó al preprocesamiento la función reducir, que achica la imagen cuando su lado mayor supera los 2000 píxeles, conservando su proporción. El servicio la aplica siempre, con limpieza o sin ella. Además, el script de la prueba piloto ahora guarda cada resultado apenas se calcula y, si se interrumpe, continúa desde donde quedó. Se agregaron dos pruebas unitarias para la reducción, con lo que el proyecto tiene 25 pruebas.
- **Commits:** `fix: reduce las imagenes grandes antes del reconocimiento`
- **Pendiente:** Resultados de la prueba piloto e imágenes de Java.

## 16/11/2026: Interfaz de carga de imágenes

- **Actividad del cronograma:** Objetivo 2, actividad 4, "Programación de la interfaz de carga de imágenes" (planificada del 01/11/2026 al 06/12/2026).
- **Qué se hizo:** Se creó la interfaz en Streamlit, organizada en las pestañas Reconocer, Corregir, Evaluar e Historial, de las cuales se implementó la pestaña Reconocer, donde el usuario carga una imagen JPG o PNG, elige la herramienta, el lenguaje y si desea limpiar la imagen, para luego ver el texto reconocido junto a la imagen, con el número de líneas, el tiempo y la posición de cada línea.
- **Decisiones:** La lista de herramientas muestra solo las disponibles y avisa el motivo cuando alguna no lo está, cumpliendo el requerimiento RNF03. Los textos de la interfaz se muestran en español, aunque algunos textos internos de Streamlit, como el botón Upload, no se pueden traducir. PaddleOCR se usa con el modelo small y un límite de 960 píxeles, ya que el modelo medium tardaba demasiado en un computador sin tarjeta gráfica, quedando además como herramienta predeterminada.
- **Commits:** `feat: agrega interfaz de carga de imagenes en streamlit`, `style: muestra en espanol los formatos permitidos del cargador`, `perf: usa el modelo small de paddleocr con limite de 960 pixeles`, `feat: elige paddleocr como herramienta predeterminada en la interfaz`
- **Pendiente:** Resultados de la prueba piloto.

## 17/11/2026: Resultados de la prueba piloto

- **Actividad del cronograma:** Objetivo 1, actividades 4 y 5, "Prueba piloto con 39 imágenes del conjunto de datos de Islam et al. (2024), junto con al menos 20 programas en Java escritos a mano por el autor" y "Selección de las herramientas HTR según precisión, disponibilidad y compatibilidad" (planificadas del 18/10/2026 al 31/10/2026).
- **Qué se hizo:** Se ejecutó piloto.py sobre las 19 imágenes de Python elegidas, con Tesseract, PaddleOCR y TrOCR, sin limpieza y con limpieza.
- **Observaciones:** PaddleOCR obtuvo el menor CER entre las herramientas locales, con 0,169 sin limpieza, con un tiempo medio de 7 segundos y un máximo de 12,8 segundos. Tesseract tuvo el CER más alto, aunque fue la única que mejoró con la limpieza, de 0,631 a 0,563. TrOCR agregó palabras que no estaban en el código en 16 de las 19 imágenes, con un tiempo medio de 97 segundos, superando los 60 segundos del requerimiento RNF01 en 13 imágenes. La limpieza empeoró a PaddleOCR y TrOCR, porque las imágenes del dataset no tienen cuadrícula.
- **Decisiones:** PaddleOCR queda como herramienta predeterminada, Tesseract como línea base y TrOCR como opción del usuario. El CER se toma como métrica principal, ya que el WER resulta muy estricto con el código, donde un espacio de más cambia una palabra completa.
- **Commits:** Ninguno, ejecución del script de la prueba piloto.
- **Pendiente:** Programar el componente corrector y escribir los programas en Java.

## 20/11/2026: Vocabulario de Java y Python

- **Actividad del cronograma:** Objetivo 3, actividad 1, "Elaboración de la lista de palabras clave, operadores y símbolos de Java y Python" (planificada del 07/12/2026 al 20/12/2026), adelantada.
- **Qué se hizo:** Se creó el módulo vocabulario.py con cuatro listas por lenguaje, que son las palabras reservadas, las funciones comunes, los operadores y los símbolos, junto con la función palabras_conocidas, que junta las palabras reservadas con las funciones comunes del lenguaje elegido.
- **Decisiones:** Las palabras reservadas se tomaron de la documentación oficial de cada lenguaje, 35 en Python y 53 en Java, contando true, false y null. Las funciones comunes, como print, range o println, se guardan aparte porque no las define el lenguaje, aunque aparecen en casi todos los ejercicios. Una prueba compara la lista de Python con el módulo keyword del propio lenguaje.
- **Commits:** `feat: agrega vocabulario de java y python para el corrector`
- **Pendiente:** Corrección de las palabras.

## 21/11/2026 - 23/11/2026: Corrección léxica

- **Actividad del cronograma:** Objetivo 3, actividad 2, "Programación de la lógica de comparación y corrección" (planificada del 07/12/2026 al 20/12/2026), adelantada.
- **Qué se hizo:** Se creó el módulo lexico.py, que compara cada palabra reconocida con el vocabulario mediante la distancia de Levenshtein con intercambio de letras vecinas, une los operadores separados, como = = en lugar de ==, además de quitar los espacios de más junto a los signos.
- **Problemas:**
  - El corrector cambiaba las variables del estudiante por palabras del vocabulario, como suma por sum.
  - También corregía el texto entre comillas, los comentarios y los docstrings, cambiando lo que el estudiante escribió fuera del código.
  - Nombres como nota1 y nota2 se unían en uno solo, por estar a distancia uno.
- **Decisiones:**
  - Antes de corregir se reúnen los nombres que define el estudiante, como los que siguen a def o for, los que reciben una asignación y los que se repiten, comparando primero con ellos.
  - El límite de distancia es de uno hasta cinco letras y de dos en las más largas, sin corregir las palabras de menos de tres letras ni los empates.
  - Solo se corrigen las partes de código de cada línea, dejando las comillas, los comentarios y las líneas que parecen una oración.
  - Los nombres que solo difieren en el número final se respetan.
- **Commits:** `feat: agrega correccion lexica por distancia de levenshtein`
- **Pendiente:** Reconstrucción de la indentación.

## 23/11/2026: Reconstrucción de la indentación

- **Actividad del cronograma:** Objetivo 3, actividad 3, "Programación de la lógica de reconstrucción de la indentación" (planificada del 07/12/2026 al 20/12/2026), adelantada.
- **Qué se hizo:** Se creó el módulo indentacion.py, que asigna el nivel de cada línea a partir de su posición horizontal, junto con el módulo servicio.py del corrector, que primero indenta y luego corrige el texto. Se agregó el script probar_corrector.py para ver el resultado de una imagen desde la terminal.
- **Decisiones:** Se abre un nivel cuando la línea empieza claramente más a la derecha o cuando la anterior termina en dos puntos en Python o en llave en Java, mientras que se cierran niveles cuando empieza más a la izquierda. La tolerancia es la mitad de la separación típica entre líneas, para adaptarse al tamaño de la letra. En Java, la llave de cierre baja un nivel. Cada nivel se escribe con cuatro espacios.
- **Commits:** `feat: agrega reconstruccion de la indentacion y servicio del corrector`
- **Pendiente:** Pestaña Corregir de la interfaz.

## 23/11/2026: Orientación de las fotos

- **Actividad del cronograma:** Objetivo 2, actividad 2, "Programación de la lógica de preprocesamiento y segmentación de las imágenes" (planificada del 01/11/2026 al 06/12/2026).
- **Qué se hizo:** Se agregó la función orientar, que endereza la foto según la orientación que guarda el celular en sus datos, antes de reducirla.
- **Problemas:** Algunas fotos tomadas con el celular se reconocían giradas, porque la imagen se guarda acostada y solo un dato interno indica cómo mostrarla.
- **Commits:** `feat: corrige orientacion, iluminacion e inclinacion de las fotos`
- **Pendiente:** Pestaña Corregir de la interfaz.

## 25/11/2026: Pestaña Corregir

- **Actividad del cronograma:** Objetivo 3, actividad 4, "Programación de la interfaz de corrección" (planificada del 07/12/2026 al 20/12/2026), adelantada.
- **Qué se hizo:** Se implementó la pestaña Corregir, que muestra el código tal como se reconoció junto a su versión corregida e indentada, con el número de líneas corregidas y dudosas, una tabla de los cambios y un cuadro editable para descargar el código final. Se creó el módulo resaltado.py, que marca en verde las palabras que cambió el corrector y en amarillo las líneas reconocidas con menos del 80 % de confianza.
- **Decisiones:** La confianza se marca por línea y no por palabra, porque PaddleOCR la entrega por línea. El código corregido se guarda en la sesión, por lo que no se pierde al cambiar de pestaña.
- **Commits:** `feat: agrega pestana corregir con resaltado de cambios`
- **Pendiente:** Recolección de PROGRAEDUCA 2026.

## 27/11/2026: Recolección de código manuscrito en PROGRAEDUCA 2026

- **Actividad del cronograma:** Objetivo 2, actividad 5, "Recolección de código manuscrito durante el evento PROGRAEDUCA 2026" (planificada del 01/11/2026 al 06/12/2026).
- **Qué se hizo:** Durante el evento, en el Edificio MEMI de la UMSS, los estudiantes copiaron a mano un programa en Java y otro en Python, de ocho programas por lenguaje, siguiendo el protocolo de recolección, con hojas de respuesta sin nombre donde cada uno marcó su consentimiento.
- **Decisiones:** Cada participante recibió un código de la tabla de asignación, de modo que los programas quedaran repartidos en partes casi iguales. Los programas 7 y 8 tienen errores puestos a propósito, para contar cuántos esconde el corrector.
- **Commits:** Ninguno, actividad de recolección.
- **Pendiente:** Fotografiar las hojas y digitar el texto de referencia de cada una.

## 28/11/2026 - 29/11/2026: Corrección de iluminación e inclinación

- **Actividad del cronograma:** Objetivo 2, actividad 6, "Ajuste del preprocesamiento con las imágenes recolectadas" (planificada del 01/11/2026 al 06/12/2026).
- **Qué se hizo:** Se agregaron al preprocesamiento las funciones iluminar, que divide la imagen entre su fondo estimado para emparejar la luz, junto con enderezar, que busca el ángulo entre -5 y 5 grados en el que las filas de tinta quedan más marcadas. El servicio ahora prepara cada imagen con orientar, reducir, iluminar y enderezar.
- **Problemas:** Aplicadas siempre, ambas correcciones empeoraron el CER medio de PaddleOCR en las 39 imágenes de Python, de 0,191 a 0,197, porque alteraban imágenes que ya estaban bien.
- **Decisiones:** Las correcciones se aplican solo cuando hacen falta. La iluminación se corrige cuando el fondo más claro es al menos 1,2 veces el más oscuro, mientras que la inclinación se corrige cuando el ángulo es de al menos un grado y mejora el contraste de las filas al menos 1,2 veces. Con esto, el CER medio bajó a 0,184, mejorando 11 imágenes y empeorando 8. Esto revierte la decisión del 12/11/2026 de no corregir la inclinación, ya que la nueva prueba piloto incluye fotos giradas o con sombras. El proyecto llegó a 62 pruebas.
- **Commits:** `feat: corrige iluminacion e inclinacion solo cuando hace falta`
- **Pendiente:** Ajustar estos umbrales con las imágenes de PROGRAEDUCA 2026.

## 29/11/2026: Título y ejes de las figuras

- **Actividad del cronograma:** Objetivo 2, actividad 2, "Programación de la lógica de preprocesamiento y segmentación de las imágenes" (planificada del 01/11/2026 al 06/12/2026).
- **Qué se hizo:** Se agregó un título a la figura de tinta por fila, junto con la descripción de lo que mide cada eje y su unidad.
- **Decisiones:** Todos los gráficos del proyecto llevarán título, junto con el eje X y el eje Y indicando lo que miden.
- **Commits:** `style: agrega titulo y ejes a la figura de tinta por fila`
- **Pendiente:** Nueva prueba piloto.

## 03/12/2026: Palabras pegadas y resaltado de espacios

- **Actividad del cronograma:** Objetivo 3, actividades 2 y 4, "Programación de la lógica de comparación y corrección" y "Programación de la interfaz de corrección" (planificadas del 07/12/2026 al 20/12/2026), adelantadas.
- **Qué se hizo:** Al aplicar el corrector sobre las 39 imágenes de Python se revisaron las líneas que cambiaba.
- **Problemas:**
  - Cuando PaddleOCR junta una palabra reservada con el nombre que sigue, como fori en lugar de for i, el corrector la cambiaba por for y se perdía la variable, como en py-17 y py-25.
  - En la pestaña Corregir, las líneas donde solo se quitaron espacios, como print (x) corregido a print(x), no mostraban ninguna marca verde.
- **Decisiones:**
  - Se agregó la función separar_pegada, que separa una palabra reservada del nombre que la sigue cuando ese nombre es una variable del estudiante, una función común o una sola letra. La letra suelta solo se separa si la palabra siguiente es reservada, ya que en py-27 fort wored terminaba como for t wored.
  - El resaltado ahora marca la pieza que quedó junto a lo que se quitó, como el paréntesis.
- **Observaciones:** Con PaddleOCR en las 39 imágenes, el CER medio sin corrector es de 0,184, mientras que con el corrector baja a 0,158. Se encontró además que una variable que aparece una sola vez, como lista, se cambia por list, lo que queda registrado como limitación. El proyecto llegó a 66 pruebas.
- **Commits:** `fix: separa palabras reservadas pegadas al nombre siguiente`, mientras que el resaltado de los espacios quitados quedó incluido en `feat: agrega pestana corregir con resaltado de cambios`.
- **Pendiente:** Nueva prueba piloto con las 39 imágenes de Python y los 20 programas en Java.

## 03/12/2026: Observaciones del tutor

- **Actividad del cronograma:** Documentación del perfil y de la tesis.
- **Qué se hizo:** Se aplicaron las observaciones del tutor al perfil y a la tesis, junto con el protocolo de la prueba del tiempo de revisión.
- **Decisiones:** Los servicios en la nube quedan fuera del alcance. Se usa ajuste del preprocesamiento en lugar de afinamiento, porque no se entrena ningún modelo. El ciclo es en cascada con una etapa de ajuste. Solo el primer momento es una prueba piloto, mientras que PROGRAEDUCA 2026 es la etapa de ajuste y los cursos de verano la evaluación final en condiciones reales. La hoja de registro de la prueba de tiempo incluye la nota de cada examen, para comparar la nota en papel con la nota con el prototipo.
- **Commits:** Ninguno, actividad documental.
- **Pendiente:** Publicar la encuesta a docentes.

## 06/12/2026: Revisión del código y subida al repositorio

- **Actividad del cronograma:** Objetivo 2, actividad 6, "Ajuste del preprocesamiento con las imágenes recolectadas" (planificada del 01/11/2026 al 06/12/2026).
- **Qué se hizo:** Antes de subir el avance se revisó todo el código, se quitaron los comentarios para dejar solo el código, se reemplazaron los números sueltos del preprocesamiento por constantes con nombre, como LADO_MAXIMO o GRIS_TINTA, además de quitar las líneas de depuración y la configuración antigua de PaddleOCR que estaban comentadas.
- **Problemas:** En la primera subida algunos archivos quedaron en una versión anterior, sin la separación de palabras pegadas, sin la corrección de iluminación e inclinación, sin la pestaña Corregir y sin el título de la figura, además de varios archivos sin el salto de línea final que pide Ruff.
- **Decisiones:** Como el avance desde el 16/11/2026 no se había subido, cada commit agrupa los archivos de una funcionalidad. Lo que faltó se subió en commits adicionales, sin reescribir el historial ya publicado.
- **Observaciones:** Las 66 pruebas pasan, junto con la revisión de estilo de Ruff.
- **Commits:** `refactor: comenta las funciones y quita codigo de depuracion`, `refactor: quita los comentarios y nombra las constantes`, `docs: actualiza bitacora`
- **Pendiente:** Nueva prueba piloto con las 39 imágenes de Python y los 20 programas en Java.

## 07/12/2026: Mejoras del corrector

- **Actividad del cronograma:** Objetivo 3, actividad 2, "Programación de la lógica de comparación y corrección" (planificada del 07/12/2026 al 20/12/2026).
- **Qué se hizo:** Al revisar las líneas que el corrector dejaba mal en las 39 imágenes de Python, se agregaron cuatro reglas.
  - La primera compara la línea completa con frases que casi todos los programas repiten, como `if __name__ == "__main__":` en Python o `public static void main(String[] args) {` en Java, reemplazándola cuando se parece lo suficiente, junto con la definición y la llamada de main cuando el programa usa esa frase.
  - La segunda cambia por in la palabra corta que sigue a la variable de un for, como en for i m str.
  - La tercera une los nombres separados por un guion largo, o por un guion cuando el nombre con guion bajo ya existe en el código, como is-prime por is_prime.
  - La cuarta revisa primero los nombres que más se repiten, para que una variable mal leída una sola vez, como p_str, se cambie por la que el estudiante usa varias veces, como r_str.
- **Problemas:**
  - Al revisar primero los nombres repetidos, los nombres de clase de Java, como Mayor, se cambiaban por la variable mayor, por lo que los nombres que siguen a class se respetan siempre.
  - Se probó una regla que agregaba los dos puntos al final de def, if o for, pero se descartó porque corregía errores reales del estudiante, que el prototipo no debe esconder.
  - Al pasar el corrector por los textos de referencia de Python y Java, que no tienen errores de reconocimiento, cambiaba 15 líneas de código correcto, como toString por String, el espacio antes de los dos puntos en el for de Java o Canvas por canvas.
- **Decisiones:** Se agregó toString a las funciones comunes de Java, los espacios antes de los dos puntos solo se quitan en Python, mientras que los nombres que solo difieren en las mayúsculas se tratan como nombres distintos. Con esto, los cambios sobre los textos de referencia bajaron de 15 a 7, que en su mayoría corresponden a la mayúscula al inicio de la línea.
- **Observaciones:** Con PaddleOCR en las 39 imágenes, el CER medio con corrector bajó de 0,158 a 0,146, sin empeorar ninguna imagen. Como las reglas se diseñaron mirando estas mismas imágenes, su efecto real se medirá con las imágenes de PROGRAEDUCA 2026 y los programas en Java. El proyecto llegó a 72 pruebas.
- **Commits:** `feat: corrige la linea main, el in del for y los nombres con guion`, `docs: actualiza bitacora`, mientras que el ajuste para Java y los nombres con mayúscula quedó en `feat: rediseña la interfaz, ajusta el corrector y usa los terminos de la tesis en el codigo`, subido el 08/12/2026.
- **Pendiente:** Nueva prueba piloto con las 39 imágenes de Python y los 20 programas en Java.

## 07/12/2026: Rediseño de la interfaz

- **Actividad del cronograma:** Objetivo 3, actividad 4, "Programación de la interfaz de corrección" (planificada del 07/12/2026 al 20/12/2026).
- **Qué se hizo:** Se rediseñó la interfaz pensando en el docente que la usará.
  - Se agregó un tema con color principal azul y un encabezado con el nombre del prototipo, ocultando el menú y el pie de página de Streamlit.
  - Las opciones pasaron a una barra lateral, mientras que las pestañas Reconocer y Corregir, que repetían la imagen y el texto reconocido, se unieron en la pestaña Revisión, que muestra en tres columnas la imagen original, el código reconocido y el corregido.
  - Al reconocer, un recuadro con barra de avance muestra cada etapa del procesamiento. Para ello, el servicio del transcriptor recibe una función opcional a la que avisa cuando empieza cada etapa.
  - Se agregaron una pantalla inicial con las condiciones de captura, tarjetas con las líneas, el tiempo, las líneas corregidas y las líneas por revisar, una leyenda de colores, junto con un signo de exclamación en las líneas de baja confianza, para no depender solo del color.
  - El archivo descargado lleva el nombre de la imagen, como py-05_corregido.py, mientras que la tabla de cambios y la posición de cada línea quedaron en secciones plegables. Bajo las columnas aparece el código final en un cuadro editable, con el botón de descarga debajo, que entrega la versión con las ediciones del docente.
  - Al ocultar el menú de Streamlit también quedaba oculto el botón para volver a abrir la barra lateral, por lo que al contraerla, o en ventanas angostas donde se contrae sola, ya no se podía abrir. Ahora solo se ocultan el menú y el pie de página, dejando a la vista ese botón.
  - Se ajustó el cargador de archivos, con el ícono de la imagen en azul, un ícono de basurero para quitarla y sin el botón para agregar más archivos, ya que se revisa una imagen a la vez. El botón de descarga ocupa el ancho de la columna, con su ícono y separado del código.
  - El código de la interfaz se separó en interfaz.py, con el flujo de la página, componentes.py, con los fragmentos HTML del encabezado, las tarjetas, la leyenda, la pantalla inicial y el recuadro de avance, junto con estilos.css, que reúne todos los estilos, incluidos los del código resaltado que antes estaban en resaltado.py.
  - Se simplificaron los textos de la interfaz, como la leyenda Baja confianza, mientras que el encabezado indica la modalidad Tesis junto con el nombre del autor.
- **Decisiones:** La opción Limpiar la imagen se marca sola al elegir Tesseract, la única herramienta que mejoró con la limpieza en la prueba piloto, mientras que con PaddleOCR y TrOCR viene desmarcada, ya que en ellas empeoró el CER en las hojas sin cuadrícula. Además, PaddleOCR aparece en la lista como recomendada, para que el docente no elija sin saberlo una herramienta menos precisa. Se probó también una línea de pasos sobre las pestañas, pero se descartó porque repetía lo que ya indican las pestañas.
- **Observaciones:** Se agregó una prueba del aviso de las etapas, con lo que el proyecto llegó a 73 pruebas.
- **Commits:** Incluido en `feat: rediseña la interfaz, ajusta el corrector y usa los terminos de la tesis en el codigo`, subido el 08/12/2026.
- **Pendiente:** Nueva prueba piloto con las 39 imágenes de Python y los 20 programas en Java.

## 07/12/2026: Cambio de modalidad y actualización de la tesis

- **Actividad del cronograma:** Documentación del perfil y de la tesis.
- **Qué se hizo:** Se cambió proyecto de grado por tesis en el perfil, la tesis y el encabezado de la interfaz, ya que el documento se presenta en la modalidad Tesis. En el Capítulo 4 se documentaron las nuevas reglas del corrector, junto con la nueva interfaz y sus capturas, mientras que los Capítulos 3 y 5 se redactaron en tiempo presente.
- **Decisiones:** El anexo del consentimiento de PROGRAEDUCA 2026 se mantiene tal como se aplicó en el evento, aunque diga proyecto de grado, porque es el documento que firmaron los participantes.
- **Commits:** Ninguno, actividad documental.
- **Pendiente:** Revisar el código archivo por archivo antes de subir los cambios del 07/12/2026.

## 08/12/2026: Revisión de nombres y estructuras del código

- **Actividad del cronograma:** Objetivo 3, actividades 2 y 4, "Programación de la lógica de comparación y corrección" y "Programación de la interfaz de corrección" (planificadas del 07/12/2026 al 20/12/2026), junto con el Objetivo 2, actividad 3, "Programación de la lógica de transcripción" (planificada del 01/11/2026 al 06/12/2026).
- **Qué se hizo:** Se revisaron archivo por archivo la interfaz, los componentes corrector y transcriptor, además de los scripts de la raíz del proyecto y el componente evaluador, para que los nombres sigan los términos del Capítulo 2 y la guía PEP 8, con estructuras simples.
  - Las funciones de la interfaz tomaron nombres más cortos, como barra_lateral, revision o descarga, mientras que el reconocimiento de la imagen pasó a la función procesar. El HTML fijo del encabezado, la leyenda y la pantalla inicial quedó en constantes de componentes.py.
  - Las condiciones escritas en una sola línea se reemplazaron por if y else, mientras que las llamadas largas se acortaron guardando antes sus valores en variables.
  - En vocabulario.py cada lista de palabras quedó como un texto aparte, mientras que en lexico.py las frases de main pasaron a constantes y el vocabulario se importa como módulo.
  - Las funciones que solo se usan dentro de su archivo llevan un guion bajo al inicio, según PEP 8, como _vecina en resaltado.py, _separar_pegada en lexico.py o _preparar en el servicio del transcriptor.
  - En los motores se usaron los términos del Capítulo 2. El motor PaddleOCR guarda la herramienta en _herramienta, ya que el objeto PaddleOCR usa por dentro un modelo de detección junto con otro de reconocimiento, mientras que el motor TrOCR guarda la red neuronal en _modelo.
  - El módulo comun/modelos.py pasó a llamarse comun/resultados.py, porque guarda las clases Linea y Resultado, que no son modelos en el sentido del Capítulo 2. Su prueba pasó a test_resultados.py, mientras que la prueba de la clase MotorHTR se movió a test_servicio.py.
  - Los números sueltos que quedaban en la inclinación y la segmentación pasaron a constantes con nombre, como ANCHO_MEDICION o PROPORCION_ALTURA.
  - En los scripts se usó herramienta en lugar de motor cuando se elige o se compara una herramienta, como en la columna herramienta del archivo de resultados de piloto.py. El script figuras.py toma los umbrales directamente de segmentacion.py, para que las figuras usen siempre los mismos valores del prototipo.
  - En metricas.py la condición del costo pasó a if y else, mientras que el mínimo de la distancia usa las variables borrar, agregar y cambiar, igual que en lexico.py.
  - Se agregaron comentarios breves a cinco funciones de lexico.py, como distancia_letras o separar_codigo, para entender rápido lo que hacen.
- **Problemas:** Streamlit 1.67 marca como obsoleta la opción use_container_width de los botones, por lo que se cambió por width="stretch". Además, en lexico.py un parámetro se llamaba modelo, palabra que en la tesis designa la red neuronal de una herramienta, por lo que se renombró. Después de subir el commit, la revisión de Ruff marcó 15 archivos con los imports sin las líneas vacías entre sus grupos, que se perdieron al pegar el código, por lo que se ordenaron con ruff check --fix en un commit aparte.
- **Decisiones:** Las comas finales que agrega Ruff al dividir una llamada en varias líneas se evitan acortando la llamada, lo que cambia la decisión del 15/11/2026 de aceptarlas. Se mantienen los nombres que usan las pruebas o que menciona la tesis, como separar_codigo, niveles, palabras_conocidas o MotorHTR, junto con resultado.motor, que guarda el nombre del motor que produjo el resultado. Las clases Linea y Resultado conservan sus anotaciones de tipo, porque las necesita dataclass para definir sus campos.
- **Observaciones:** Antes y después de los cambios, el corrector devolvió el mismo texto en 156 casos, que son las 39 imágenes de Python y los textos de referencia, cada uno en Python y en Java. El preprocesamiento y la segmentación dieron el mismo resultado en 25 fotos de la prueba piloto, mientras que Tesseract reconoció igual tres imágenes. Las figuras de tinta por fila y de segmentación quedaron idénticas a las anteriores. Las 73 pruebas pasan, junto con la revisión de estilo de Ruff.
- **Commits:** Por falta de tiempo, los cambios del 07/12/2026 y del 08/12/2026 se subieron juntos en un solo commit, `feat: rediseña la interfaz, ajusta el corrector y usa los terminos de la tesis en el codigo`, seguido de `style: ordena los imports y simplifica las metricas`, que incluye esta bitácora.
- **Pendiente:** Antes de la nueva prueba piloto, renombrar resultados.csv a resultados_19.csv, porque su columna motor ahora se llama herramienta. Nueva prueba piloto con las 39 imágenes de Python y los 20 programas en Java.

## 08/12/2026: Programas en Java y secciones pendientes de la tesis

- **Actividad del cronograma:** Objetivo 1, actividad 4, "Prueba piloto con 39 imágenes del conjunto de datos de Islam et al. (2024), junto con al menos 20 programas en Java escritos a mano por el autor" (planificada del 18/10/2026 al 31/10/2026), junto con la documentación de la tesis.
- **Qué se hizo:** Se prepararon 20 programas cortos en Java para la prueba piloto, de java-01 a java-20, cada uno con su versión digital como texto de referencia. En la tesis se agregaron la tabla de estos programas, junto con tablas pendientes para la segunda ejecución de la prueba piloto, los umbrales del preprocesamiento que se revisarán con PROGRAEDUCA 2026 y el efecto del componente corrector sobre esas imágenes. También se describió la recolección de PROGRAEDUCA 2026 junto con los pasos del ajuste, se agregaron a la tabla de dificultades del transcriptor las fotos giradas y la corrección de iluminación e inclinación, además de explicar en el Capítulo 3 cómo se nombran las funciones según PEP 8 y los términos del Capítulo 2.
- **Decisiones:** Los programas cubren la lectura con Scanner, las condicionales, los ciclos, los arreglos, las cadenas, los métodos y una clase con constructor. Cada uno se compiló y ejecutó antes de copiarlo, mientras que su texto de referencia se pasó por el componente corrector sin que este cambiara ninguna línea, para que las diferencias que se midan se deban solo al reconocimiento. Los programas se copian uno por hoja, sin corregir ni abreviar nada, por lo que si una hoja no coincide con su referencia se vuelve a escribir. Las secciones que dependen de estas pruebas quedan con sus tablas vacías hasta tener los resultados.
- **Problemas:** Al revisar las hojas de PROGRAEDUCA 2026 se encontró que unos pocos participantes escribieron con lapicero rojo, mientras que el resto usó los bolígrafos azules o los lápices que se entregaron en el evento, aunque las hojas del programa pedían copiar con bolígrafo. Por otro lado, para reducir el costo, las hojas de respuesta se imprimieron en blanco y negro, por lo que su cuadrícula es gris y no celeste como la del papel cuadriculado con el que se diseñó la limpieza. Además, los formatos de esa recolección dicen proyecto de grado, porque se imprimieron antes del cambio a la modalidad Tesis.
- **Decisiones adicionales:** Las hojas con lapicero rojo, única irregularidad, se procesan aparte, sin usarlas para ajustar los umbrales, registrando su resultado como una observación sobre los límites del preprocesamiento. Las hojas con lápiz forman parte de la muestra, aunque sus resultados se analizan por separado de las escritas con bolígrafo, porque su trazo es más claro, por lo que las condiciones de captura del Capítulo 4 ahora incluyen el lápiz. Con la cuadrícula gris se comprobará si el umbral de gris de la tinta también la separa, ajustándolo si hace falta. Las hojas de respuesta de PROGRAEDUCA 2026 se mantienen tal como las firmaron los participantes, con una nota en el Anexo D que explica por qué dicen proyecto de grado. El protocolo de esa recolección, que nadie firmó, cambió proyecto de grado por tesis sin modificar sus instrucciones, que siguen pidiendo tinta negra o azul tal como se aplicaron, mientras que los formularios de los cursos de verano y de la prueba del tiempo de revisión, que todavía no se usaron, se regeneraron con la palabra tesis. En la tesis se corrigieron los títulos del MSc. Vladimir Costas y de la Dra. Patricia Elizabeth Romero Rodríguez. Al revisar la tesis completa, el Anexo C pasó a describir la impresión en blanco y negro, los bolígrafos azules y lápices entregados, junto con el reparto de los programas en partes casi iguales, mientras que las introducciones de los anexos sobre los cursos de verano y la prueba del tiempo de revisión se redactaron en presente, porque esas actividades todavía no se realizan.
- **Commits:** `docs: actualiza bitacora`
- **Pendiente:** Copiar a mano y fotografiar los 20 programas en Java, renombrar resultados.csv a resultados_19.csv y ejecutar la segunda prueba piloto. Fotografiar las hojas de PROGRAEDUCA 2026 y digitar su texto de referencia.

## 08/12/2026: Encuesta a docentes, requerimientos y anexo del código

- **Actividad del cronograma:** Objetivo 3, actividad 6, "Envío de la encuesta a los docentes de los cursos introductorios de programación" (planificada del 07/12/2026 al 20/12/2026), junto con la documentación del perfil y de la tesis.
- **Qué se hizo:** La docente de Taller de Grado indicó que no había recibido el formulario de la encuesta, porque cambió de correo, por lo que se le envió hoy, pidiendo ajustar su fecha en el cronograma. El envío pasó a ser la actividad 6 del objetivo 3, cuyo periodo incluye el 08/12/2026, mientras que el análisis de las respuestas pasó a ser la actividad 8 del objetivo 5, donde se comparan con el tiempo de revisión medido en la prueba. La metodología del perfil indica que la encuesta recibe respuestas hasta el 31/12/2026, igual que el Anexo E de la tesis.
  - En la tesis, el requerimiento RF04 pasó a decir que el prototipo permite al usuario eliminar el fondo y las líneas del papel, como hace la casilla Limpiar la imagen, mientras que la sección de verificación de los requerimientos ahora tiene una tabla con el estado de cada uno.
  - Se agregó el Anexo G con el enlace al repositorio, su organización y algunos fragmentos del código, citado desde el Capítulo 3.
  - La impresión de las hojas de respuesta de PROGRAEDUCA 2026 en blanco y negro se describe como una decisión tomada antes del evento, considerando la cantidad de participantes que se esperaba, mientras que la plantilla de esas hojas pasó a tener la cuadrícula gris, igual que las hojas impresas.
  - En el cronograma del perfil, las filas de los objetivos 2 y 5 se dividieron en dos partes, porque eran más altas que una página y se cortaba el final del objetivo 5.
  - En el repositorio, el README dice ahora Tesis en lugar de Proyecto de Grado, junto con las instrucciones para correr la interfaz y la prueba piloto, mientras que se quitó el archivo .env.example, que guardaba las claves de los servicios en la nube que quedaron fuera del alcance.
- **Decisiones:** Por indicación de la docente, todos los documentos dicen tesis, salvo la copia del consentimiento firmado en PROGRAEDUCA 2026 del Anexo D, que se mantiene tal como se firmó, con la nota que lo explica. El envío de la encuesta no se ubicó en los objetivos 1 o 2, porque sus periodos terminaron antes del 08/12/2026. Los fragmentos del Anexo G se copiaron tal como están en el repositorio, eligiendo los que muestran los patrones Estrategia y Fachada, el orden del componente corrector y la reconstrucción de la indentación.
- **Commits:** `docs: actualiza readme y quita las claves de la nube`, `docs: actualiza bitacora`
- **Pendiente:** Recibir las respuestas de la encuesta hasta el 31/12/2026 y completar el Capítulo 1 junto con el Anexo E. Copiar a mano y fotografiar los 20 programas en Java, además de fotografiar las hojas de PROGRAEDUCA 2026.

## 09/12/2026: Revisión final del perfil, avance de la tesis y formulario

- **Actividad del cronograma:** Objetivo 3, actividad 6, "Envío de la encuesta a los docentes de los cursos introductorios de programación" (planificada del 07/12/2026 al 20/12/2026), junto con la documentación del perfil y de la tesis.
- **Qué se hizo:** Se revisó el perfil completo antes de entregarlo, comprobando que cubra las observaciones de las dos rondas del tutor, para luego compararlo oración por oración con la tesis, que se entrega como avance.
  - En el perfil, el párrafo de la encuesta ya no tiene espacios en blanco, sino que explica lo que pregunta, mientras que la cita de Thabane et al. (2010) sigue el mismo formato que las demás. El objetivo 4 dice desempeño en lugar de rendimiento, igual que la tesis, mientras que la portada dice Docente de la materia.
  - En el cronograma se quitó la palabra comparativa de las tablas de resultados, se aclaró que la actividad 5 del objetivo 5 la hace el autor, mientras que la 6 la hacen los docentes o auxiliares, además de ubicar cada recurso junto a las actividades que lo usan, como el protocolo, las hojas impresas y las hojas cuadriculadas de PROGRAEDUCA 2026.
  - En el protocolo de PROGRAEDUCA 2026 se cambió afinar por ajustar el preprocesamiento, además de indicar que se entregaron bolígrafos azules y lápices, sin tocar las hojas que llenaron los participantes.
  - En la tesis, el Capítulo 3 describe las dos ejecuciones de la prueba piloto igual que el Capítulo 4, la medición del componente corrector con PROGRAEDUCA 2026 se presenta como parte de sus pruebas de funcionamiento, el diagrama de contenedores aclara que la base de datos se implementa junto con el componente evaluador, mientras que la referencia de Zhi y Metoyer (2017) usa su DOI.
  - En el formulario de la encuesta, la descripción dice tesis en lugar de Proyecto de Grado, conservando el mismo enlace.
  - Se eliminó un repositorio de git sin remoto que se había creado por error en la carpeta del usuario, sin afectar al repositorio del proyecto.
- **Decisiones:** El perfil se mantiene en futuro por ser la planificación, mientras que la tesis está en presente o pasado. La prueba piloto quedará en la tesis como una sola ejecución con 39 imágenes de Python junto con 20 programas en Java, reemplazando los resultados de la primera ejecución con 19 imágenes en lugar de cambiarles el número.
- **Commits:** `docs: actualiza bitacora`
- **Pendiente:** Copiar a mano y fotografiar los 20 programas en Java, correr piloto.py con las 39 imágenes de Python junto con ellos, contar y fotografiar las hojas de PROGRAEDUCA 2026, además de recibir las respuestas de la encuesta hasta el 31/12/2026.

## 10/12/2026: Programas en Java, hojas de PROGRAEDUCA 2026 y ajuste del preprocesamiento

- **Actividad del cronograma:** Objetivo 1, actividad 4, "Prueba piloto con 39 imágenes del conjunto de datos de Islam et al. (2024), junto con al menos 20 programas en Java escritos a mano por el autor" (planificada del 18/10/2026 al 31/10/2026), junto con el objetivo 2, actividades 5 y 6, "Recolección de código manuscrito durante el evento PROGRAEDUCA 2026, siguiendo el protocolo de la recolección" y "Ajuste del preprocesamiento con las imágenes recolectadas", además de la documentación del perfil y de la tesis.
- **Qué se hizo:** Se copiaron a mano y fotografiaron los 20 programas en Java, uno por hoja cuadriculada, para luego recortar cada foto y enderezarla, sin aplicar ningún filtro, digitando su texto de referencia tal como quedó escrito.
  - El programa java-16 se volvió a copiar después de revisar la primera hoja, mientras que los errores que se cometieron sin querer al copiar los demás programas se conservaron en sus referencias, ya que se trata de lo que realmente está escrito.
  - Se fotografiaron las 108 hojas de PROGRAEDUCA 2026, entregadas por 54 participantes, recortando cada una para quitar el encabezado, con lo que también desaparece el código SIS que algunos escribieron, para luego digitar su texto de referencia tal como lo escribió cada persona.
  - Se ejecutó piloto.py con Tesseract y PaddleOCR sobre las 39 imágenes de Python junto con las 20 de Java, además de las 106 hojas utilizables de PROGRAEDUCA 2026, mientras que TrOCR se ejecutó en el computador del autor, primero sobre la prueba piloto, con un tiempo medio de 18,9 segundos por imagen sin limpieza, superando los 60 segundos en 2 de las 59 imágenes, y después sobre las 106 hojas de PROGRAEDUCA 2026, ya con los umbrales ajustados.
  - Se revisaron los umbrales del preprocesamiento con las hojas de PROGRAEDUCA 2026, probando un valor menor y otro mayor para cada uno, además de medir el componente corrector sobre esas hojas sin cambiar sus reglas.
  - En la tesis, la prueba piloto pasó a presentarse como una sola ejecución con 39 imágenes de Python junto con 20 de Java, mientras que se completaron las tablas del ajuste del preprocesamiento, del desempeño antes y después del ajuste, junto con el efecto del componente corrector, tanto en español como en inglés.
- **Decisiones:**
  - Dos hojas en blanco, A61_P2 y A57_J1, se excluyeron, por lo que se usaron 106 hojas, 56 en Java y 50 en Python. Cada hoja se clasificó según el lenguaje que realmente contiene, ya que cuatro participantes escribieron en Java sobre una hoja de Python, mientras que uno escribió en Python sobre una hoja de Java.
  - Las hojas incompletas o con cambios propios del participante se conservaron tal como están.
  - Tres participantes, A34, A35 y A54, indicaron ser estudiantes de secundaria. Por consulta con el tutor se decidió incluir sus hojas, ya que no habrá otra oportunidad de recolección, mientras que el recorte del encabezado quita la carrera y el semestre de las imágenes. Para las figuras de la tesis se usarán hojas de estudiantes universitarios.
  - Las hojas se clasificaron por tinta, con 62 en bolígrafo azul, 21 en lápiz, 19 en bolígrafo negro, 2 en bolígrafo rojo y 2 en bolígrafo morado, analizando los resultados también por separado.
  - En la limpieza, el nivel de gris máximo de la tinta pasó de 110 a 150, mientras que la diferencia entre el azul y el rojo pasó de 35 a 25, porque mejoraron el CER medio de Tesseract con limpieza en las hojas de PROGRAEDUCA 2026 y en las dos partes de la prueba piloto. Un nivel de 180 mejoraba más las hojas de PROGRAEDUCA 2026, pero dejaba sin texto siete fotos de la prueba piloto. Los umbrales de la reducción, la iluminación y la inclinación se mantuvieron, porque sus cambios no mejoraron el CER medio de PaddleOCR o empeoraban imágenes que ya se reconocían bien.
  - TrOCR no se usó para revisar los umbrales, porque no es la herramienta predeterminada ni usa la limpieza por defecto, por lo que se ejecutó sobre PROGRAEDUCA 2026 una vez fijados los nuevos umbrales.
  - PROGRAEDUCA 2026 se usa en el ajuste del preprocesamiento del componente transcriptor, tal como indican su protocolo y el cronograma, por lo que el ajuste se probó con PaddleOCR para los umbrales de la reducción, la iluminación y la inclinación, mientras que los de la limpieza se probaron con Tesseract, que es la herramienta que la usa.
  - Como se reunieron 106 hojas, 56 en Java y 50 en Python, el alcance del perfil y de la tesis pasó de decir al menos 60 programas en cada lenguaje a decir al menos 100 programas entre ambos lenguajes.
  - Los programas de los 54 participantes coinciden con la tabla de asignación del protocolo, cuyas casillas Usado se marcaron en una copia digital del protocolo, siendo A80 el último código usado.
- **Observaciones:** En PROGRAEDUCA 2026, TrOCR sin limpieza obtuvo un CER medio de 0,491 en Python y de 0,509 en Java, mejor que Tesseract sin limpieza en 71 de las 106 hojas, aunque peor que PaddleOCR en 105. Con limpieza subió a 0,536 y 0,569. Su tiempo medio fue de 39,1 segundos por hoja, con un máximo de 86,4, superando los 60 segundos en 15 hojas sin limpieza, 14 de ellas en Java, mientras que PaddleOCR no pasó de 4,4 segundos. Por ello PaddleOCR sigue como herramienta predeterminada y la lentitud de TrOCR se reporta como una limitación.
- **Problemas:** En las hojas de PROGRAEDUCA 2026, el componente corrector subió levemente el CER en Python, porque quita el espacio antes de un paréntesis, mientras que muchos participantes lo dejaron al escribir, por lo que en la tesis se reporta también el CER sin contar los espacios. Además, el componente corrector cambió por su forma correcta los 12 errores puestos a propósito que PaddleOCR reconoció tal como estaban escritos, lo que confirma la utilidad de marcar en verde en la interfaz lo que cambió el componente corrector.
- **Commits:** `fix: ajusta los umbrales de la limpieza con PROGRAEDUCA 2026`, `docs: actualiza bitacora`
- **Pendiente:** Recibir las respuestas de la encuesta hasta el 31/12/2026 para completar el Capítulo 1 junto con el Anexo E, además de construir el componente evaluador.
