# Blind Commander by Nemoviz

Scripts de JAWS y complemento de NVDA para Total Commander.

## Qué es

Scripts para JAWS y un complemento para NVDA que hacen Total Commander totalmente utilizable con un lector de pantalla. Funcionan con Total Commander en cualquier idioma de la interfaz y con su configuración de fábrica. No cambian la configuración de Total Commander.

Los scripts y el complemento funcionan igual y usan las mismas teclas. Donde las teclas difieren, el manual las indica por separado para cada lector de pantalla.

## Qué aporta

- Paneles de archivos: las flechas leen solo el nombre del elemento, los demás datos están en Alt+1 a Alt+9. La selección siempre se oye.
- Pestañas de carpetas, lista de pestañas e historial de directorios: siempre sabe en qué pestaña está y dónde.
- Diálogos de Total Commander: preguntas y confirmaciones se oyen al abrirse, y un diálogo completo se lee con un solo atajo.
- Copiar, mover y eliminar: progreso a petición y cada 25 segundos, sin porcentajes constantes.
- Lister (F3): modo de vista, búsqueda y posición en el archivo.
- Comparación por contenido, sincronización de directorios y cambio de nombre múltiple: legibles, y cada uno con una revisión del resultado completo en una ventana virtual (Alt+Mayús+V).
- Los controles sin nombre tienen ahora sus nombres propios, con pocas excepciones.

## Qué necesita

- Total Commander 11, de 64 bits. Los scripts y el complemento se hicieron sobre él; las versiones anteriores, bajo su propia responsabilidad.
- Con JAWS: JAWS 2025 o posterior.
- Con NVDA: NVDA 2026.1 o posterior, las versiones anteriores bajo su propia responsabilidad. El complemento funciona también con Total Commander de 32 bits.

## Instalación

El instalador ofrece tres casillas: JAWS, NVDA y la configuración recomendada de Total Commander, e instala una, dos o todas. Para JAWS busca las versiones instaladas de JAWS 2025 y posteriores y coloca los scripts en cada una. Para NVDA entrega el complemento a NVDA, que lo instala de la forma habitual. La configuración recomendada es opcional: antes se muestra la lista de cambios, y el archivo de configuración existente se guarda como copia.

Con NVDA: el complemento no puede funcionar junto con otros complementos para Total Commander. Desactívelos o elimínelos antes de instalar.

## Idioma

Lo que el lector de pantalla dice y viene de Total Commander sigue el idioma de Total Commander. Los mensajes propios de los scripts y del complemento existen en 21 idiomas: los 19 que trae Total Commander, más el croata y el serbio.

- Con JAWS: elige el idioma de los mensajes en Quick Settings (Insert+V).
- Con NVDA: los mensajes siguen el idioma de NVDA.

## Ayuda

- Con JAWS: Insert+F1 da ayuda sobre el lugar donde está, Insert+H la lista de teclas de los scripts, e Insert+F1 pulsado dos veces rápidamente abre el manual completo.
- Con NVDA: la ayuda del complemento está en el administrador de complementos, y las teclas se cambian en NVDA en Preferencias, Gestos de entrada, categoría Total Commander.

El manual completo: [manual-es.md](manual-es.md).

## Escríbanos

Los diálogos de los plugins de Total Commander suelen ser diálogos normales de Windows, que el lector de pantalla lee por sí mismo. Si encuentra una parte de Total Commander o de un plugin que no se lee, [escríbanos](mailto:support@nemoviz.org).

## Autores y licencia

Diseño y proyecto: Nemoguća vizija. Programación: Claude (Anthropic).

Scripts de JAWS: licencia MIT. Complemento de NVDA: licencia GPL-2.0.
