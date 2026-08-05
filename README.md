# Modelado y Simulación de Robots en Robótica Lúdica

### Análisis de recurso audiovisual: Roboliga Virtual — Fútbol de robots en Webots

---

**Estudiante:** Cristian Carrera — Matrícula [removed]  
**Institución:** Instituto Tecnológico de las Américas (ITLA)  
**Programa:** Tecnólogo en Inteligencia Artificial  
**Asignatura:** Robótica Inteligente  
**Docente:** Rina Familia  
**Área de trabajo seleccionada:** Robótica Lúdica  
**Fecha:** 4 de agosto de 2026

---

## 1. Delimitación del área de trabajo

La **robótica lúdica** es la aplicación de plataformas robóticas como mediadoras del aprendizaje a través del juego, la competencia y la exploración. No se define por la tecnología empleada sino por la intención pedagógica: el robot es un objeto de pensamiento, no un fin productivo.

Sus rasgos distintivos frente a la robótica industrial o de servicio son:

| Dimensión | Robótica industrial | Robótica lúdica |
|---|---|---|
| Objetivo primario | Productividad, precisión, repetibilidad | Motivación, pensamiento computacional, colaboración |
| Restricción dominante | Tiempo de ciclo, tolerancia (µm) | Costo de entrada, curva de aprendizaje |
| Métrica de éxito | OEE, throughput | Participación, transferencia de aprendizaje |
| Complejidad del robot | Alta (6+ GDL, dinámica no lineal) | Deliberadamente baja (2 GDL típicos) |

Esa simplificación deliberada es lo que hace al área especialmente adecuada para simulación: un robot de tracción diferencial con dos motores tiene un modelo cinemático cerrado, analíticamente tratable y computacionalmente barato de integrar en tiempo real.

---

## 2. Recursos localizados

El enunciado exige localizar un recurso donde se realice la **modelación y simulación** de un robot del área. Se seleccionaron dos videos complementarios, porque cada verbo del enunciado se cubre mejor en un recurso distinto: uno muestra la construcción del modelo, el otro muestra su ejecución en un entorno competitivo real.

### 2.1 Video principal — Simulación

| Campo | Dato |
|---|---|
| **Título** | Roboliga Virtual 2023 — Fútbol de robots en Webots R2023a |
| **Enlace** | https://www.youtube.com/watch?v=2mApsVk3mqA |
| **Idioma** | Español |
| **Contexto** | Roboliga Virtual — campeonato latinoamericano de Sumo, Fútbol Robótico y Rescate RoboCup |
| **Sitio oficial** | https://virtual.roboliga.ar/ |
| **Código fuente** | https://github.com/GIRA/rcj-soccer-sim |
| **Simulador base** | Webots R2023a (Cyberbotics Ltd.) |

**Por qué este recurso.** Es la adaptación latinoamericana del simulador oficial de RoboCupJunior Soccer, modificada con controladores *proxy* que permiten programar los robots en cualquier lenguaje. Los organizadores declaran explícitamente que el entorno se monta sobre un motor físico con rozamiento y colisiones, al punto de que los robots vuelcan, se enganchan y se levantan. Esa declaración es relevante para el análisis: confirma que se trata de simulación dinámica y no de animación cinemática.

El campeonato cubre tres modalidades —Sumo, Fútbol y Rescate— con categorías infantil (9-12), juvenil (13-18) y libre. Es robótica lúdica en sentido estricto: competencia, juego y aprendizaje como fin primario.

### 2.2 Video complementario — Modelación

| Campo | Dato |
|---|---|
| **Título** | Tutorial 6: Robot de 4 ruedas — Webots |
| **Autor** | Elian Pérez |
| **Enlace** | https://www.youtube.com/watch?v=4Q7-1Gg4zLY |
| **Idioma** | Español |
| **Contenido** | Construcción de un robot desde cero: cuerpo, cuatro ruedas y sensores |

Este video cubre el verbo **modelación** de forma explícita: define la geometría del cuerpo, monta los actuadores de rueda y añade los dispositivos sensoriales dentro del árbol de escena de Webots. El video principal muestra el modelo ya construido en operación; este muestra cómo se construye.

### 2.3 Recursos de respaldo técnico

| Recurso | Enlace | Aporte |
|---|---|---|
| Artículo revisado por pares sobre SoccerSim | https://doi.org/10.3389/frobt.2022.915322 | Especificación formal del modelo del robot y validación empírica |
| Repositorio oficial RCJ SoccerSim | https://github.com/robocup-junior/rcj-soccersim | Código del árbitro automático y controladores de ejemplo |
| Documentación técnica | https://robocupjuniortc.github.io/rcj-soccersim/ | Guía de instalación y API |
| Simulador Webots | https://cyberbotics.com | Motor físico ODE, licencia Apache 2.0 |
| Introducción a Webots (español) | https://www.youtube.com/watch?v=zdLL8uPx8L8 | Controles básicos del simulador |

### 2.4 Justificación de la selección

El conjunto satisface los dos verbos del enunciado de forma verificable:

- **Modelación:** existe un modelo geométrico, físico, cinemático y sensorial definido del robot, especificado como archivos PROTO de Webots y descrito formalmente en la literatura revisada por pares.
- **Simulación:** el modelo se ejecuta sobre un motor de física con detección de colisiones y fricción, en un entorno con reglas, árbitro automático y registro de resultados exportables.

Además aporta **validación empírica**, algo poco común en recursos divulgativos: el entorno fue sometido a competencias internacionales reales, no solo a una demostración.

---

## 3. Análisis del modelado del robot

### 3.1 Modelo geométrico y físico

El robot simulado es un cuerpo cúbico de 8 × 8 × 8 cm con tracción diferencial de dos ruedas independientes y sin mecanismo pateador. El único actuador controlable por el programa del estudiante es la velocidad angular de cada motor, expresada en radianes por segundo.

**Decisión de diseño relevante:** los autores simplificaron intencionalmente la geometría a un cubo. La alternativa —modelar la carrocería real de los robots de competencia física, que varían entre equipos— habría aumentado el costo computacional del cálculo de colisiones sin aportar valor pedagógico. Es un ejemplo claro del principio de que un modelo debe ser tan simple como el objetivo lo permita, y no más.

### 3.2 Modelo cinemático

Para un robot de tracción diferencial, con $R$ el radio de rueda, $L$ la distancia entre ruedas y $\omega_R, \omega_L$ las velocidades angulares de cada rueda:

**Velocidad lineal y angular del cuerpo:**

$$v = \frac{R(\omega_R + \omega_L)}{2}$$

$$\omega = \frac{R(\omega_R - \omega_L)}{L}$$

**Integración de la pose** $\mathbf{q} = [x, y, \theta]^T$ en el marco global:

$$\dot{x} = v\cos\theta, \qquad \dot{y} = v\sin\theta, \qquad \dot{\theta} = \omega$$

**Interpretación:** el término $(\omega_R + \omega_L)$ gobierna el avance y el término diferencial $(\omega_R - \omega_L)$ gobierna el giro. Ambos están desacoplados en el espacio de actuación pero acoplados en el espacio de configuración, lo que produce la restricción **no holónoma** característica: el robot no puede desplazarse lateralmente. Formalmente:

$$\dot{x}\sin\theta - \dot{y}\cos\theta = 0$$

Esta restricción es la razón por la que un robot diferencial no puede alcanzar cualquier pose por interpolación directa y necesita maniobras. Es también la principal fuente de dificultad para los estudiantes que programan estrategias de aproximación al balón.

**Ley de control diferencial:** dado un error de orientación hacia el objetivo $e_\theta$, la corrección se aplica de forma antisimétrica sobre ambas ruedas:

$$u = K_p e_\theta + K_i \int e_\theta \, dt + K_d \frac{de_\theta}{dt}$$

$$\omega_R = v_{base} + u, \qquad \omega_L = v_{base} - u$$

### 3.3 Modelo sensorial

La configuración sensorial actual de cada robot incluye:

| Sensor | Función | Modelo de incertidumbre |
|---|---|---|
| GPS | Posición absoluta del robot | Ruido añadido |
| Compás | Orientación (vector hacia el norte del marco del dispositivo) | Ruido añadido |
| 4 × Ultrasónico | Uno por cara; detección de robots rivales | Incertidumbre interpolada linealmente: 0 % a distancia mínima, 5 % a distancia máxima |
| IR de balón | Detección del balón, que emite señal infrarroja de alcance limitado | Oclusión por otros robots |
| Lidar | Solo en retos técnicos: detección de robots que bloquean la portería | — |

**Este es el punto técnicamente más interesante del recurso.** En versiones tempranas, el supervisor transmitía las posiciones exactas del balón y de todos los robots por canal de comunicación. Los autores eliminaron ese *ground truth* deliberadamente y obligaron al robot a depender de sensores ruidosos con alcance limitado.

La consecuencia de diseño es profunda: al restringir el alcance del emisor IR del balón, el sistema **fuerza estructuralmente la colaboración**. Un robot solo no puede mantener observabilidad del estado del juego; el equipo debe intercambiar información para reconstruirlo. La restricción sensorial, no una regla arbitraria, es lo que genera el comportamiento cooperativo. Es un ejemplo de diseño de incentivos por vía física en lugar de por vía normativa.

---

## 4. Análisis del entorno de simulación

### 4.1 Plataforma base

Webots es un simulador de robótica de código abierto mantenido por Cyberbotics Ltd. desde 1998, disponible para Linux, macOS y Windows. Incluye biblioteca de robots, sensores, actuadores y materiales, y admite controladores en Python, Java, C y C++. SoccerSim se construyó sobre el mundo de demostración `soccer.wbt` distribuido con Webots, adaptándolo a las reglas de RoboCupJunior. Las versiones empleadas fueron R2021a (competencia demo) y R2021b (competencia oficial).

### 4.2 Campo y reglas

| Parámetro | Valor |
|---|---|
| Dimensiones del campo | 1.50 × 1.30 m, superficie plana con muros perimetrales |
| Robots por equipo | 3 (frente a 2 en la competencia física) |
| Duración del partido | 20 min (dos tiempos de 10 min) |
| Puntos neutrales | 7 |
| Umbral de falta de progreso | 15 s |
| Permanencia máxima en área penal | 15 s |

### 4.3 Arquitectura del árbitro automático

El árbitro se implementa como un **objeto supervisor** de Webots —una entidad con capacidad de leer y manipular otros objetos del mundo simulado— escrito en Python 3, con separación de responsabilidades en múltiples archivos bajo paradigma orientado a objetos.

El sistema emite eventos discretos con marca de tiempo real y de partido: `MATCH_START`, `MATCH_FINISH`, `KICKOFF`, `GOAL`, `LACK_OF_PROGRESS`, `INSIDE_PENALTY_FOR_TOO_LONG`. Estos eventos pasan por un manejador central extensible que los serializa a un archivo JSON Lines denominado *reflog*.

**Lectura de ingeniería:** es una arquitectura basada en eventos con manejadores desacoplados. El mismo flujo de eventos alimenta la visualización HTML5 con marcas de tiempo navegables, el registro de auditoría y potenciales integraciones externas, sin acoplar el árbitro a ninguno de esos consumidores. El repositorio incluye además pipeline de integración continua con verificación de estilo y pruebas unitarias sobre el código del árbitro.

### 4.4 Comunicación y salida de resultados

Cada robot monta dispositivos Emitter y Receiver. Los equipos operan en canales distintos, de modo que no es posible interceptar mensajes rivales. El módulo de grabación de video usa la API de Webots y exporta en MP4 o HTML5. El sistema puede ejecutarse en modo *headless* dentro de un contenedor Docker, lo que permite paralelizar la simulación de un torneo completo entre varias máquinas.

---

## 5. Validación empírica del recurso

| Evento | Equipos inscritos | Equipos participantes | Países |
|---|---|---|---|
| SoccerSim @ RoboCup Worldwide 2021 | 61 | 39 | 17 |
| SoccerSim Demo 2021 | 50 | 41 | 18 |
| Póster virtual RCJ Soccer 2020 | 20 | 20 | 9 |
| RCJ Soccer 2019 (físico, referencia) | 60 | 53 | 23 |

En la encuesta posterior (34 respuestas de ~60 equipos), la valoración media del evento fue 8.11/10 y la probabilidad media de recomendarlo 8.85/10. Ante la pregunta sobre participación futura, el 80 % respondió afirmativamente y el 20 % restante de forma condicional, sin respuestas negativas.

**Observación crítica:** el dato más relevante no es la satisfacción sino el contraste 2020 vs. 2021. Con ambos eventos gratuitos, la competencia simulada atrajo más del doble de equipos que la sesión de pósteres virtuales. Esto sugiere que la mecánica competitiva —no la virtualidad en sí— es el motor de participación. El corolario para la robótica lúdica es directo: la simulación funciona como sustituto pedagógico cuando conserva la estructura de reto, y falla cuando se reduce a una demostración pasiva.

---

## 6. Comparación con alternativas del área

| Herramienta | Enfoque | Modelado explícito | Física 3D | Costo | Barrera de entrada |
|---|---|---|---|---|---|
| **SoccerSim / Webots** | Fútbol robótico competitivo | Sí (PROTO + cinemática) | Sí (ODE) | Libre | Media |
| Open Roberta Lab | Robots educativos (LEGO, mBot, micro:bit) por bloques | No | No (2D) | Libre | Muy baja |
| Erebus (RCJ Rescue) | Rescate simulado sobre Webots | Sí | Sí | Libre | Media |
| RCJA SoccerSim (Australia) | Fútbol en navegador, bloques/JavaScript | No | No (2D cenital) | Libre | Muy baja |
| Junior Cup Simulator (Irán) | Fútbol 3D, 4 ruedas omnidireccionales | Sí | Sí | Libre | Alta |

**Criterio de selección aplicado:** Open Roberta Lab tiene la barrera de entrada más baja y es excelente para introducir el pensamiento computacional, pero **no realiza modelado del robot** en sentido ingenieril: no expone parámetros geométricos, dinámicos ni de ruido sensorial. Para el propósito de esta actividad —que exige explícitamente *modelación y simulación*— resulta insuficiente. El simulador iraní modela un robot omnidireccional de cuatro ruedas, más rico cinemáticamente, pero su control es sustancialmente más difícil y ejecuta el código del robot en un proceso separado del simulador, lo que degrada la integración.

SoccerSim ocupa el punto de equilibrio: modelo suficientemente formal para analizarlo, suficientemente simple para que un estudiante lo controle.

---

## 7. Limitaciones y brecha sim-to-real

Ningún análisis de simulación es completo sin declarar dónde el modelo deja de ser válido.

1. **Motor físico.** Webots utiliza ODE. La fricción se modela con aproximaciones de cono de Coulomb; el comportamiento de contacto rueda-superficie no reproduce deslizamiento fino ni desgaste. Las ganancias PID sintonizadas en simulación rara vez transfieren 1:1 al hardware real.

2. **Dinámica de actuadores no modelada.** El robot simulado recibe velocidad angular como comando directo. Un motor DC real tiene constante de tiempo eléctrica y mecánica, zona muerta, backlash del reductor y saturación de corriente. La respuesta en escalón real es de primer o segundo orden, no instantánea.

3. **Divergencia geométrica deliberada.** El campo simulado (1.50 × 1.30 m) no coincide con el físico (1.93 × 1.32 m), y los robots simulados carecen de pateador. Una estrategia optimizada en simulación no es directamente portable a la competencia física.

4. **Modelo de ruido simplificado.** La incertidumbre del ultrasónico se interpola linealmente entre 0 % y 5 %. Los sensores ultrasónicos reales presentan errores no lineales dependientes del ángulo de incidencia, la absorción del material y ecos múltiples.

5. **Riesgo pedagógico.** La ausencia de fallos de hardware elimina una parte legítima del aprendizaje en robótica: depuración electromecánica, tolerancias de montaje y gestión de energía.

**Conclusión sobre las limitaciones:** SoccerSim es un excelente entorno para desarrollar estrategia, percepción y control de alto nivel. No sustituye la experiencia de construcción física. Los propios autores lo posicionan como alternativa accesible ante restricciones de costo, no como reemplazo.

---

## 8. Conclusiones

1. La robótica lúdica presenta una combinación favorable para la simulación: modelos cinemáticos cerrados, bajo número de grados de libertad y objetivos evaluables mediante métricas discretas (goles, tiempo, pases).

2. SoccerSim documenta un ciclo completo de ingeniería: modelado geométrico y cinemático, definición del modelo sensorial con incertidumbre, implementación de reglas mediante supervisor, validación en competencia internacional e iteración a partir de retroalimentación de usuarios.

3. La decisión de eliminar el *ground truth* sensorial y sustituirlo por sensores ruidosos de alcance limitado es la contribución técnica más valiosa del recurso: convierte una restricción física en un incentivo de diseño para la colaboración multiagente.

4. La simulación reduce sustancialmente la barrera económica de entrada a la robótica educativa, un factor determinante en países en desarrollo. La República Dominicana está en esa categoría: un entorno gratuito, multiplataforma y sin requerimiento de hardware es directamente aplicable al contexto local.

5. La brecha sim-to-real debe declararse explícitamente. Un modelo útil no es un modelo fiel; es un modelo cuyas simplificaciones son conocidas y acotadas.

---

## 9. Referencias

Cyberbotics Ltd. (2026). *Webots: Open-source robot simulator*. https://cyberbotics.com

GIRA. (2023). *rcj-soccer-sim: Versión del simulador de fútbol de RoboCupJunior para Roboliga Virtual* [Repositorio de software]. GitHub. https://github.com/GIRA/rcj-soccer-sim

Martins, F. N., Matejov, A., & Šuppa, M. (2022). Moving robotics competitions virtual: The case study of RoboCupJunior Soccer Simulation (SoccerSim). *Frontiers in Robotics and AI, 9*, 915322. https://doi.org/10.3389/frobt.2022.915322

Matejov, A., Šuppa, M., Sugiura, H., Martins, F. N., Dankel, M., & Jaiclin, M. (2021). *RCJ Soccer Sim* [Documentación de software]. https://robocupjuniortc.github.io/rcj-soccersim/

Michel, O. (2004). Cyberbotics Ltd. Webots™: Professional mobile robot simulation. *International Journal of Advanced Robotic Systems, 1*(1), 39–42. https://doi.org/10.5772/5618

Open Roberta. (2026). *Open Roberta Lab*. Fraunhofer IAIS. https://lab.open-roberta.org

Pérez, E. (2021, 13 de febrero). *Tutorial 6: Robot de 4 ruedas | Webots* [Video]. YouTube. https://www.youtube.com/watch?v=4Q7-1Gg4zLY

RoboCupJunior Soccer Technical Committee. (2021). *RoboCupJunior Soccer Simulation Rules*. https://robocupjuniortc.github.io/soccer-rules-simulation/rules.html

RoboCupJunior Technical Committee. (2021). *rcj-soccersim* [Repositorio de software]. GitHub. https://github.com/RoboCupJuniorTC/rcj-soccersim

Roboliga Virtual. (2023, 28 de julio). *Roboliga Virtual 2023 — Fútbol de robots en Webots R2023a* [Video]. YouTube. https://www.youtube.com/watch?v=2mApsVk3mqA

Roboliga Virtual. (2026). *Roboliga Virtual: Campeonato latinoamericano de Sumo, Fútbol Robótico y Rescate*. https://virtual.roboliga.ar/

---

*Documento elaborado como entregable de la actividad de modelado y simulación de robots del área de Robótica Lúdica. Publicado el 4 de agosto de 2026.*
