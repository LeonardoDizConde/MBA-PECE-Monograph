# Diseño y tipografía

Dónde viven las decisiones visuales (`thesis-toolkit/latex/page-template.tex`) y por qué. Los números de sección son
de las Directrices de la USP, 5.ª edición. Volver al [índice](README.md).

## Página (2.2)

| Ítem | Valor |
| --- | --- |
| Papel | A4 |
| Color del texto | negro (colores solo en ilustraciones; los enlaces también son negros) |
| Texto del cuerpo | 12 pt |
| Cita larga, nota al pie, número de página, leyenda, fuente | 10 a 11 pt |
| Márgenes (digital) | izquierdo y superior 3 cm; derecho e inferior 2 cm |
| Interlineado | 1,5 en el texto; simple en citas largas, notas, referencias, leyendas, fuentes, ficha catalográfica |
| Número de página | arriba a la derecha, desde la Introducción; las hojas cuentan desde la hoja de rostro (2.2.2) |

Los márgenes predeterminados de abntex2 ya coinciden, así que no se sobrescribe nada. Estas reglas se
verifican con pruebas sobre el PDF terminado: [pruebas y releases](16-tests-and-releases.md).

## Fuente

Las directrices no nombran ninguna familia tipográfica. La plantilla base usa Helvetica (un sustituto
libre y métricamente compatible con Arial); `pucsp/computer-science` usa Times. Para cambiarla, edita
`thesis-toolkit/latex/packages.tex` (cargar la fuente) y `thesis-toolkit/latex/page-template.tex` (`\familydefault`).

## Títulos

Las secciones primarias empiezan en página nueva y la numeración es progresiva hasta el quinto nivel; el
título va a la izquierda, después del número (2.3). Los tamaños se redujeron respecto de los de abntex2 al
rango de 12 a 14 pt.

| Nivel | Estilo |
| --- | --- |
| 1 Capítulo | unos 14 pt, negrita, mayúsculas |
| 1.1 Sección | negrita |
| 1.1.1 Subsección | negrita cursiva |
| 1.1.1.1 | normal |
| 1.1.1.1.1 | cursiva |

La jerarquía se ve en todos los niveles, y el índice repite el mismo resalte. Los títulos sin numeración
(RESUMO, SUMÁRIO, REFERÊNCIAS) van centrados con el estilo de sección primaria.

## Leyendas (2.6 y 2.7)

El título va encima de la figura o tabla, con la etiqueta y el número separados del título por un guion
largo. La "Fonte:" (fuente) y la "Legenda:" opcional van debajo, en tamaño reducido.

## Párrafos

Base: sangría de primera línea de 1,3 cm y ningún espacio extra entre párrafos (la sangría los separa).
1,3 cm es el valor del modelo canónico de abntex2: la NBR 14724 y las directrices no fijan ni la
sangría ni el espacio entre párrafos. Todas las plantillas usan este valor. Sobrescribe las
preferencias en el `\templatesetup` de una plantilla, no en `page-template.tex`.

## Número de página y título de la portada

El número va solo en el encabezado, arriba a la derecha (en el verso, en `twoside`, a la izquierda).
El estilo de abntex2 también imprime el título del capítulo en las hojas de continuación, algo que las
directrices no piden y que invade el margen superior; el toolkit no lo imprime. El título de la portada
y de la hoja de rostro va en 14 pt, negrita, como en los modelos de Word.
