# Revisión del CV frente al Manual de Especificaciones Técnicas CVN v1.4.3

Documento revisado: `build/main.pdf` (68 páginas), generado a partir de los `.tex` de `secs/`.
Referencia: `documentacion/Manual de Especificaciones Técnicas_CVN_V_1.4.3.pdf`.

## Criterios de la revisión

- En el CVN **todos los campos de los ítems son "Recomendados"** (no hay campos estrictamente obligatorios). Por tanto, las observaciones no se refieren a "campos obligatorios que faltan", sino a tres planos:
  1. **Clasificación**: que cada mérito esté en el apartado CVN que le corresponde.
  2. **Campos recomendados clave**: los que, aunque no obligatorios, son los que usan las comisiones de evaluación (p. ej., en publicaciones: índice de impacto, cuartil, posición, ISSN/DOI, posición de firma).
  3. **Coherencia y formato**: fechas (`dd/mm/yyyy`, `mm/yyyy` o `yyyy`), nombres, duplicidades, datos contradictorios, marcadores de posición ("placeholders") y erratas que hacen que el mérito **no quede reflejado de forma correcta**.
- El CV es un documento LaTeX en texto libre, **no una exportación CVN-XML**. Que muchos ítems no estén desglosados en campos CVN es esperable y no es por sí mismo un error; las observaciones de "campos" se incluyen solo donde su ausencia afecta a la evaluabilidad del mérito.
- Solo se listan los puntos que **pueden no ser correctos**. Lo que es correcto no se comenta.

> **Las tres incidencias más relevantes para el CVN** son: (A) la sección de artículos JCR no aporta índices de impacto/cuartil/posición salvo en un caso; (B) hay **duplicidades** de un mismo mérito en varios apartados (capítulos de libro ↔ congresos, evaluación de tesis ↔ tribunales, responsable de laboratorio, etc.) que inflan el cómputo; (C) hay **fechas futuras e incoherentes** y varios *placeholders* sin rellenar.

---

## 0. Datos personales / Identificación (000.010)

- ~~**ResearcherID y ORCID** (`cabecera_experiencia_investigadora.tex`) están en el apartado 5 (Experiencia científica). En el CVN el "Identificador digital de autor" (000.010.000.260/270) pertenece a **Identificación y contacto**.~~ ✅ **Resuelto**: trasladados a `datos_personales.tex` (sección 1).
- ~~Coherencia menor: el correo en el CV es `alvaro.garcia@upm.es`; verificar que es el que se desea publicar.~~ ✅ Confirmado: se mantiene `alvaro.garcia@upm.es`.

## 2. Situación profesional (010)

### Contratos / Situación profesional anterior (`contratos.tex`)
- ~~**Clasificación dudosa**: "Tesorero – Asociación Juvenil ATZ" y "Tesorero – Asociación Educando" se consignan como *contratos y puestos de trabajo*.~~ ✅ **Resuelto**: eliminadas de `contratos.tex`; el cargo de tesorero se conserva en "Otros méritos" (`otros_actividad_tecnologica.tex`).
- ~~**Datos contradictorios entre apartados** para esas mismas entidades (ATZ, Educando).~~ ✅ **Resuelto** al eliminar la versión de `contratos.tex`; quedan solo las fechas de "Otros méritos" (Educando 1998‑2011, ATZ 2006‑2012).
- ~~**Orden no cronológico** de los puestos con los cargos asociativos intercalados.~~ ✅ **Resuelto**: tras quitar las entradas asociativas, los contratos quedan en orden cronológico inverso (2021 → 2003).

### Cargos / Adjunto a Dirección (`cargos_estatutarios.tex`)
- ~~**Duración mal calculada**: 30/04/2014 – 22/04/2018 son **≈ 3 años 11 meses**, no "4 años y 19 días".~~ ✅ **Resuelto**: corregido a "3 años y 11 meses".

### Tareas de coordinación (`otros_coordinacion.tex`)
- ~~**Duración mal calculada**: Coordinador del Máster MIO 12/03/2010 – 11/2012 son **≈ 2 años 8 meses**, no "2 años y 2 meses".~~ ✅ **Resuelto**: corregido a "2 años y 8 meses".
- ~~**Duplicidad**: "Responsable del Laboratorio" aparece aquí **y** en 6.2.3 Gestión I+D+i (`responsable_laboratorio.tex`).~~ ✅ **Resuelto**: eliminada de "Tareas de coordinación"; se mantiene en Gestión I+D+i (`responsable_laboratorio.tex`), que es el apartado CVN que le corresponde (060.020.040).

### Tareas de representación (`representacion.tex`)
- ~~Última entrada (Consejo de Departamento, dic 2000 – dic 2002) **fuera de orden** y posible duplicación con la tercera (2005‑2007).~~ ✅ **Aclarado y resuelto**: son **dos mandatos distintos** del mismo Consejo (dic 2000–dic 2002 y 2005–2007); no eran duplicado. Reordenadas en orden cronológico inverso (2005‑07 → 2000‑02).
- ~~Formato de fechas mixto: rango metido en el campo inicio ("1/9/2005‑‑31/7/2007").~~ ✅ **Resuelto**: separado en `Fecha de inicio: 01/09/2005` / `Fecha de finalización: 31/07/2007`.

## 3. Formación académica recibida (020)

- ~~**Doctorado** (`titulacion_universitaria.tex`): falta el **Director/a de tesis** (campo CVN 020.010.020.170), recomendado para el doctorado.~~ ✅ **Resuelto**: añadido "Director de tesis: Luis Miguel Arreche Bedia".
- ~~**Idiomas** (`idiomas.tex`): la columna **"Comprensión auditiva" está vacía** para los tres idiomas (portugués, francés, inglés). El CVN (060/020.060) contempla nivel por destreza; conviene completarla o eliminarla.~~ ✅ **Resuelto**: completada la comprensión auditiva (portugués A1, francés B2, inglés A1).
- ~~Los cursos de inglés/francés listados bajo "Idiomas" son en realidad **cursos recibidos**; encajarían mejor en "Formación especializada" que dentro del nivel de idiomas (no es un error grave, pero mezcla dos cosas).~~ ✅ **Resuelto**: trasladados a `cursos_especializacion.tex` (Formación especializada); `idiomas.tex` conserva solo la tabla de niveles por destreza.

## 4. Actividad docente (030)

### Encuestas de evaluación docente (030.010.000.280–.330)
- ~~**Misclasificación de módulo**: las encuestas al alumnado figuraban en el módulo 6, bajo *Períodos de actividad evaluados* (`actividades_cientificas_tecnologicas/evaluacion_docente.tex`). El CVN 060.030.070 está reservado a períodos evaluados y complementos (su campo *Nombre de la actuación*, 060.030.070.160, solo admite **Sexenio CNEAI / Quinquenio / Otros**). La evaluación de la calidad de la docencia es un **atributo de cada entrada de docencia impartida** (ítem 030.010): calificación obtenida (.280), calificación máxima posible (.290), entidad de evaluación (.300), tipo de entidad (.520) y tipo de evaluación (.320), cuya tabla `CVN_EVALUATION_A` incluye el valor **290 «Encuesta»**.~~ ✅ **Resuelto**: trasladadas al módulo 4 como `actividad_docente/evaluacion_calidad_docencia.tex`, dentro de *Formación académica impartida*. DOCENTIA se mantiene en 060.030.070, que sí es su apartado.
- ~~**Dato no evaluable**: el resultado se resumía en prosa ("puntuaciones aproximadamente entre 3.2 y 5.0 sobre 5"), sin desglose por asignatura y curso, mientras la tabla detallada estaba comentada en el `.tex` y desactualizada.~~ ✅ **Resuelto**: la tabla se genera ahora con `scripts/extraer_encuestas.py` a partir de la hoja `encuestas` de `docencia_resumen_ag.xlsx` y de los PDF de Politécnica Virtual (`cursos_academicos/*/encuestas_*`). 83 valoraciones en 20 cursos (2002/2003–2025/2026).
- ~~**Escala incoherente**: se declaraba "escala institucional de 1 a 5" para un período que llega a 2022/2023, cuando desde 2021/2022 la UPM puntúa sobre 10.~~ ✅ **Resuelto**: la escala se consigna por curso en la columna *Máx.* (campo .290) y el resumen normaliza sobre 10.
- **Pendiente**: `encuestas_mcio2_2324.pdf` está **vacío (0 bytes)**; el valor de ese curso procede del xlsx y no tiene respaldo documental. Volver a descargarlo.
- **Pendiente**: faltan las encuestas de **2019/2020 y 2020/2021** (docencia con venia docendi) y las de 2003/2004–2004/2005 (UC3M), que solo constan como "resultados positivos" sin desglose.
- **Pendiente de coherencia con el certificado de docencia**: hay encuestas de Advanced Simulation Methods (2011/2012), Logística Industrial (2015/2016) y MCIO I (2012/2013) en cursos que el certificado del DIOAEE no acredita. Las incidencias quedan listadas como `% TO-DO` en la cabecera del `.tex` generado.

### Docencia no oficial (`cursos_seminarios.tex`)
- **Placeholders sin rellenar** en la última entrada: `Nombre del evento: -.` y `Ciudad de celebración: Madrid, Desconocido.` Debe completarse o eliminarse.

### Dirección de TFE (`direccion_pfc/tfg/tfm/tfm_inv/tesis.tex`)
- Apartado CVN 030.040: la mayoría de entradas no distinguen explícitamente el campo **Alumno/a**, **Calificación** y **Tipo de proyecto** de forma homogénea (van en texto libre). Es admisible, pero la heterogeneidad dificulta el volcado a CVN.
- **Numeración continua artificial** entre subapartados (`\setcounter`: TFM‑inv arranca en 53, TFG en 60, TFM en 107). Da una secuencia única que puede inducir a error sobre cuántos hay de cada tipo.
- **Erratas que afectan al dato** (ejemplos): "Espiga Fernándhez", "Pimer premio", "ortorgado", "exprience", "Predaza", "espaciontemporal", "poítica cliente.posición", "VRP" sin definir; "Calificación; 10" (puntuación). No invalidan el mérito pero conviene corregir.
- TFG en curso y becas: en `tutorias_academicas.tex`, "Beca de colaboración UPM. **Curso 23/23**" (errata; probablemente 22/23 o 23/24).

### Material docente (030.070) (`material_docente.tex`)
- **Misclasificación / duplicidad**: varias entradas son **comunicaciones a congreso**, no material docente:
  - "Software packages for production management teaching… POMS 2007" (congreso, con ISSN).
  - Sanmartín et al. (2025) ICIEIM (Springer) y García‑Castellano et al. (2023) ICIEIM H5P → estas **se repiten** en `eventos_formacion_docente.tex` y/o en capítulos/congresos.
  - El CVN las situaría en "Trabajos en congresos" (060.010.020), no en material docente.

### Proyectos de innovación docente (030.080) (`innovacion_educativa.tex`)
- Formato **heterogéneo**: la mayoría usa campos CVN (Título, Tipo de participación, Entidad financiadora, Fechas), pero "Director del concurso OPTIMULA" va en texto libre sin esos campos.
- **EELISA**: la narrativa indica presupuesto total 5.000.000 € y, a la vez, "Importe concedido: 5.000 €" (incoherencia aparente; aclarar cuál es la cuantía del titular). Falta "Tipo de participación".
- A una entrada (ABA‑OP) le falta el salto de línea tras "Miembro de equipo." (defecto de maquetación).

### Eventos orientados a formación docente (030.090) (`eventos_formacion_docente.tex`)
- **Mezcla de tipos y duplicidad**: junto a eventos con campos CVN hay **capítulos/comunicaciones de congreso** con ISBN y páginas (X y XI Congreso de Ingeniería de Organización, Carrasco‑Guerrero 2007, etc.) que reaparecen en `material_docente.tex` y en las secciones de congresos del apartado 6. Un mismo trabajo se está contando en hasta 3 sitios.

### Otros méritos docentes
- **Tribunales de tesis** (`tribunales_tesis.tex`): la última entrada empieza con "**36666**Evaluador Experto…" (caracteres espurios). Además, "Evaluador externo/documental" de tesis (Tordecilla, Martínez Ortiz, Cáceres) **se repite** en "Tareas de revisión" (apartado 6).
- **Tribunales de TFT** (`tribunales_tft.tex`): "Grado en Ingeniería de **Dastos** y Sistemas" (errata "Datos", aparece 2 veces). Heterogeneidad: unas entradas indican rol (Presidente/Vocal/Secretario) y otras no.

## 5. Experiencia científica y tecnológica (050)

### Grupos de investigación (050.010) (`grupo_investigacion.tex`)
- **Dos entradas para el mismo grupo** "Ingeniería de Organización y Logística" con **IP distinto** (Miguel Ortega Mier / Álvaro García Sánchez) y fechas que no casan (25/01/2006‑17/09/2025 frente a inicio 18/09/2005). Aclarar si son periodos distintos o es una duplicación.
- **Fecha futura**: "Grupo de Innovación Educativa… Fecha de inicio: **01/09/2026**" (posterior a la fecha actual). Y la otra entrada del mismo grupo termina el **31/08/2026** (también futura). Revisar.
- El Grupo de Innovación Educativa es de **innovación docente**; encaja mejor en el apartado 030 (docencia) que en grupos de investigación I+D+i, salvo que se justifique.

### Proyectos competitivos (050.020.010) (`proyectos_competitivos.tex`)
- **Errata en fechas**: "ComputerCOOP… TRA2013‑48180‑C3‑3‑P. **20º4‑20º7**" → debería ser 2014‑2017.
- **Entrada incompleta**: "INSAMBLE…" no tiene código, entidad financiadora, IP ni fechas.
- Campos recomendados ausentes en la mayoría: **cuantía, modalidad, ámbito, nº de investigadores, grado de contribución** (050.020.010.170). Varias sí traen código e IP, pero el grado de participación del titular no se explicita de forma sistemática.

### Proyectos no competitivos (050.020.020) (`proyectos_no_competitivos.tex`)
- **Duplicidad clara**: "Tecnología basada en analítica prescriptiva… ruteo de vehículos 'enriquecidos'" aparece **dos veces** (una en texto libre — 29.000 €, nov‑2024, 13 meses — y otra con campos estructurados — inicio 23/11/2024, 29.000 €). Es el mismo proyecto.
- Formato muy **heterogéneo** (unos con campos CVN completos y otros en texto libre).

### Propiedad industrial e intelectual (050.030.010) (`registros_propiedad_intelectual.tex`)
- **Incoherencia de tipo**: se etiqueta como "Registro de la propiedad **intelectual**" pero se rellena "**Nº de patente**: M‑003316/2012" y "Tipo de propiedad **industrial**". Un registro de propiedad intelectual (copyright) no tiene nº de patente; el campo CVN de patente no aplica aquí.
- **Inconsistencia de código**: "Cód. de referencia/registro: 12/RPTI‑00**34**16/2012" frente a "Nº de patente: M‑00**33**16/2012" (3416 vs 3316). Revisar cuál es correcto.
- **Nombre del registro**: "MODE**SIM**FERR" en el título frente a "MOD**SIM**FERR" en el comentario/cuerpo. Unificar.

### Resultados de transferencia (050.030.020) (`resultados_transferencia.tex`)
- Falta fecha de fin / estado actual de la actividad (solo inicio 27/07/2011).

## 6. Actividades científicas y tecnológicas (060)

### Artículos en revistas JCR (060.010.010) (`articulos_jcr.tex`) — *punto crítico*
- **Faltan los indicios de calidad** que dan sentido al apartado: salvo el artículo de *TOP* (que sí trae "Índice de impacto 0.756, posición 70/75, Q4"), **ninguna** otra entrada incluye **índice de impacto, categoría, posición ni cuartil** (campos CVN 060.010.010.180/240/250/260/330). Para un apartado titulado "ISI‑JCR" esto es lo más relevante a corregir.
- **Clasificación dudosa**: hay revistas que **no son JCR** o son revistas técnicas/no indexadas mezcladas aquí (p. ej. *Dyna* en varios años, *Dirección y Organización*, *Hydrocarbon Processing*). Conviene separar JCR de no‑JCR con criterio del año de publicación.
- **Probable duplicado**: ítem 3 ("Goti‑Elordi… Optimización del punto de pedido… *Dyna* 85(6), 473‑479, 2010") e ítem 7 ("Goti‑Elordi… Optimización del punto de pedido… *DYNA* 88(1), 12‑13, 2013") parecen el **mismo artículo** con año/volumen/páginas distintos.
- **Erratas en datos**: ítem 21 "González‑Santander de la Cruz, **G6**." (sobra el 6); ítem 6 páginas "585**593**" (falta guion); falta ISSN/DOI en la mayoría.
- **Fechas futuras / "in press"**: ítems datados en **2026** (*Information* 17(5); *Expert Systems with Applications* 328). Verificar estado real (aceptado/en prensa/publicado) y la coherencia volumen‑año.

### Artículos no indexados (`articulos_no_jcr.tex`)
- **Misclasificación + duplicidad**: ítem 3 "Ortega‑Mier… *In Metaheuristics in the Service Industry* (pp. 63‑81), Springer" es un **capítulo de libro** (de hecho figura también en `capitulos_libros.tex`), no un artículo de revista.
- **Duplicado**: ítem 10 e ítem 12 son el **mismo trabajo** ("Pulido… Optimization methods for the operating room management under uncertainty… *Journal of Applied Operational Research* 6(3), 145‑157").
- Ítem 11: incoherencia de año ("*International Journal of Production Management*. 2013" con cabecera 2014).

### Libros completos (`libros_completos.tex`)
- Las dos primeras entradas son **edición de actas/abstracts de congreso** ("Autor de *Proceedings…*", "Editor de *Book of abstracts…*"), no libros de autoría propia; en CVN se acercan más a edición de actas.
- **ISBN malformado**: "978‑UPM Press. ISBN: 84‑18661‑18‑1" (el "978‑UPM Press" sobra/está mal).

### Capítulos de libros (`capitulos_libros.tex`) — *duplicidad importante*
- Numerosos capítulos son **comunicaciones de congreso ICIEIM/CIO** publicadas por Springer (LNNS/Lecture Notes) que **también figuran** en `congresos_int_con_actas.tex` (Sierra/Casanova, Granados‑Romero, Castro‑Freibott PSO, Jahed, Mardones, etc.). Aparecen como capítulo **y** como congreso: doble cómputo. Decidir en qué apartado se consignan.

### Trabajos en congresos (060.010.020)
- **Etiqueta LaTeX duplicada** en `main.tex`: `\label{con-nac-sin-actas}` se usa para *congresos internacionales sin actas* y para *nacionales sin actas* (defecto técnico; provoca referencias cruzadas ambiguas).
- Entradas **sin año** (p. ej. en `congresos_int_con_actas.tex` la de *International Conference on Artificial Intelligence*, Las Vegas; en `congresos_int_sin_actas.tex` la *22nd EURO*, Praga). El año es un dato recomendado clave.
- En `congresos_int_con_actas.tex`, la sección "Pendientes de publicación" tiene un **anidamiento de listas defectuoso** (un `item` Mardones queda colgando y el cierre de entornos no es limpio).

### Actividades de divulgación (060.010.040) (`divulacion.tex`)
- La primera entrada agrupa **tres eventos distintos** bajo un único "Título del trabajo: Participación en Jornadas" con viñetas "(‑)". Deberían ser entradas separadas.
- La mesa redonda DSA y el *Benicàssim Tech* aquí citados **se repiten** en `mesas_redondas_presidencias.tex` y `ponencias_invitadas.tex`.

### Tareas de revisión (060.060) (`revision.tex`)
- **Duplicidad con tribunales de tesis**: las evaluaciones de tesis (Tordecilla, Martínez Ortiz, Cáceres, etc.) figuran aquí y en `tribunales_tesis.tex`.
- Errata: "16th Int    ernational" (espaciado roto).

### Comités científicos / Organización (060.020.010 y 060.020.030)
- En `comites_cientificos_congresos.tex` la 4.ª entrada es "Miembro del comité **organizador**", que corresponde a *Organización de actividades I+D+i* (060.020.030), no a comité científico; además se solapa con `organizacion_jornadas.tex`.

### Gestión I+D+i – Responsable de laboratorio (`responsable_laboratorio.tex`)
- **Duplicado** de la entrada ya incluida en "Tareas de coordinación" (apartado 2). Consignar una sola vez.

### Estancias en centros (060.010.050) (`estancias_centros.tex`)
- **Clasificación**: varias "estancias" son **movilidad docente Erasmus** (intercambio de profesores), no estancias de investigación en centros de I+D+i; el CVN 060.010.050 es para estancias de I+D+i. Conviene separar docencia de investigación.
- **Duplicidad**: "Curso del programa Athens: *Economic Policies*. ENGREF, París, nov‑2000" aparece aquí como estancia y también en `cursos_especializacion.tex` como curso recibido.

### Premios (060.030.050) (`premios.tex`)
- Errata de curso: "El Vector de Oro… curso **2015/2015**" (debería ser 2014/2015 o 2015/2016; la siguiente entrada ya es 2015/2016).

### Períodos de actividad evaluados (060.030.070) (`periodos_reconocidos.tex` y `docentia.tex`)
- ~~Las **encuestas docentes** colgaban de este apartado.~~ ✅ **Resuelto**: trasladadas al módulo 4 (ver *Encuestas de evaluación docente* en el apartado 4). Aquí quedan solo sexenios/quinquenios y DOCENTIA, que es un procedimiento de evaluación oficial ligado a complemento y encaja en la definición del ítem.
- Errata: "**Tamos** de investigación/transferencia" → "**Tramos**".
- **Incoherencias de duración**: un sexenio = 6 años y un quinquenio = 5 años, pero se listan tramos de longitud distinta:
  - Transferencia "1 (2011‑2018)" → 7 años.
  - Quinquenios de formación "2015‑2022" → 7 años (los otros son de 5).
  Revisar los rangos.

### Tribunales de selección (`tribunales_seleccion.tex`)
- **Fecha imposible**: "Secretario… plaza nº 005 de la resolución rectoral de **2 de diciembre de 2017**… **Mayo de 2016**". La fecha de actuación (mayo 2016) es anterior a la resolución (dic 2017). Corregir.

### Otros méritos / Resumen de congresos asistidos (`congresos.tex`)
- **Entradas‑placeholder incompletas** al final: "DSA Catania", "CIO Sevilla", "BenicasimTech", "ValencianTech" — sin fecha ni lugar; deben completarse o eliminarse.
- Errata: "MadridTech… organizado por la **Universitad Politécnica de Madrid (UPV)**" → UPM (y "Universidad").

### Otros méritos (`otros_actividad_tecnologica.tex` y `otros.tex`)
- **Duplicidad**: el voluntariado en ATZ y en Cáritas/Cristóbal Colón aparece tanto en `otros_actividad_tecnologica.tex` como en `secs/otros.tex`.
- Incoherencia de fechas de los cargos asociativos respecto a `contratos.tex` (ver apartado 2).

---

## Resumen de acciones recomendadas (orden de prioridad para CVN)

1. **Artículos JCR**: añadir índice de impacto, cuartil, categoría y posición (o reclasificar a "no indexadas" las que no sean JCR). Añadir ISSN/DOI.
2. **Eliminar duplicidades** entre apartados: capítulos ↔ congresos; artículos ↔ capítulos; evaluación de tesis ↔ tribunales ↔ revisión; responsable de laboratorio; divulgación ↔ mesas/ponencias; otros méritos ↔ otros.
3. **Corregir fechas**: futuras (grupo innovación 2026), imposibles (tribunal selección), duraciones mal calculadas (Adjunto Dirección, coordinador MIO), y los "20º4‑20º7".
4. **Rellenar/eliminar placeholders**: "Desconocido", "‑", "DSA Catania", "CIO Sevilla", etc.
5. **Reclasificar** méritos a su apartado CVN correcto (cargos asociativos, material docente que son congresos, estancias docentes vs. I+D+i, comité organizador). ✅ Hecho para las **encuestas docentes**, que pasan del módulo 6 (060.030.070) al módulo 4 (030.010).
6. **Corregir erratas** en datos de identificación de méritos (nombres, "Dastos", "Tamos", "G6", ISBN/ISSN, páginas).
