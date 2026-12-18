# Blind Commander by Nemoviz

Complemento para JAWS y NVDA.

## Antes de empezar

Este manual describe solo lo que los scripts y el complemento cambian o añaden. Todo lo demás en Total Commander funciona como se describe en su ayuda, y su lector de pantalla lo lee por sí mismo.

Los nombres y textos que vienen de Total Commander (nombres de los paneles, títulos de las columnas, nombres de las vistas) se pronuncian en el idioma de Total Commander. Los ejemplos de este manual son del Total Commander en español.

## Ayuda en el programa

- Si usa JAWS: Insert+F1 da ayuda sobre el lugar donde está (panel, Lister, comparación, sincronización, lista de pestañas). Insert+H da la lista de teclas de los scripts, e Insert+F1 pulsado dos veces rápidamente abre el manual completo. Insert+Q dice la versión de los scripts.
- Si usa NVDA: la ayuda del complemento se abre desde el administrador de complementos. Todas las teclas del complemento se pueden cambiar en Preferencias, Gestos de entrada, categoría Total Commander.

## Introducción y lo básico

Total Commander, que hasta 2002 se llamaba Windows Commander, nació como versión para Windows de Norton Commander para DOS. Norton Commander era una interfaz de DOS que facilitaba el trabajo en la línea de comandos, y en tiempos de DOS, e incluso de los primeros Windows 3.x, apenas había un ordenador sin él. Con Windows 95 y versiones posteriores perdió su sentido, porque tenía ciertas limitaciones. Symantec sacó Norton Commander 95, pero era muy lento y pesado y no cuajó. Mientras tanto, Christian Ghisler, programador suizo, empezó en 1993 a desarrollar Windows Commander, que más tarde rebautizó como Total Commander por la palabra "Windows" en el nombre. En el uso diario resultó mejor y más capaz, los usuarios lo adoptaron y se sigue desarrollando hoy. Más información en www.ghisler.com.

El principio básico es tener dos paneles abiertos a la vez, izquierdo y derecho. Cada uno muestra una carpeta de su disco, por ejemplo C:\Windows y D:\Documentos. Con atajos de teclado puede hacer toda una serie de operaciones con archivos y carpetas entre los dos paneles. Además de las operaciones habituales, puede comprimir, es decir archivar, y descomprimir los formatos más comunes como .zip, .rar y .7z, sin tener instalados esos programas, porque Commander los admite por sí mismo.

Además ofrece una herramienta de cambio de nombre múltiple muy potente, sincronización de directorios, comparación de archivos por contenido, cliente FTP, acceso a la red y más. Y por último, pero no menos importante, en Total Commander puede crear su propio menú Inicio totalmente a su gusto, de modo que no necesite en absoluto el menú Inicio de Windows.

En el sitio oficial encontrará también muchos plugins que amplían sus funciones, pero eso se lo dejamos a usted.

### Las acciones más comunes y sus atajos

- Tab: pasar de un panel a otro
- Alt+F1 y Alt+F2: cambiar de unidad en el panel izquierdo o derecho
- F5: copiar
- F6: mover
- F7: nueva carpeta
- F8 o Supr: eliminar
- Mayús+F5: copiar un archivo o carpeta en el mismo lugar, con otro nombre
- Mayús+F6: cambiar el nombre
- Alt+F5: crear un archivo comprimido
- Alt+F6: descomprimir
- F2: actualizar el panel
- F3: ver (Lister)
- F4: editar (archivos de texto, en el Bloc de notas por defecto)

Total Commander cubre casi todas sus funciones con atajos de teclado, y los encontrará todos en su ayuda oficial. La lista de arriba es lo mínimo para orientarse si está empezando con Total Commander.

La mayor parte del trabajo de estos scripts de JAWS y de este complemento de NVDA consiste en que todo lo relacionado con los paneles, todos los diálogos y ventanas adicionales se lean correctamente y que toda su información esté disponible, para que sepa lo que está haciendo. Como Commander tiene realmente una excelente cobertura de atajos, los scripts no añaden muchos propios: solo lo que había que añadir más allá de Commander y de las órdenes habituales del lector de pantalla.

Más detalles a continuación.

## Paneles de archivos

### Moverse

- Flecha arriba y Flecha abajo recorren los archivos y carpetas.
- El elemento ".." le lleva a la carpeta superior, y también oye adónde lleva, por ejemplo ".. Documentos".
- F2 y Control+R actualizan el panel, con un sonido breve.

### Pasar de un panel a otro

Total Commander se divide en un panel izquierdo y uno derecho, entre los que se pasa con Tab. Al pasar se anuncia el panel (izquierdo o derecho), y si el panel tiene varias pestañas abiertas, también el número de la pestaña activa, y luego el elemento en el que está.

### Seleccionar

En Total Commander se selecciona tradicionalmente con la tecla Insert. Como Insert es por defecto la tecla del lector de pantalla, eso era un poco incómodo. Por suerte, Total Commander también permite seleccionar con la barra espaciadora, y eso resolvió el problema.

Cuando pulsa la barra espaciadora sobre un elemento, oye "seleccionado", y al pulsarla de nuevo sobre el mismo elemento "no seleccionado". Para seleccionar varios elementos, basta con recorrer la lista con las flechas y seleccionar por el camino con la barra espaciadora lo que necesite. A diferencia del Explorador de Windows, no necesita mantener pulsado Control.

Nota: la barra espaciadora sobre una carpeta calcula su tamaño y lo muestra en lugar de &lt;DIR&gt; en la columna de tamaño de la vista Completo. Con carpetas grandes puede tardar; puede desactivarlo en el menú Configuración, Opciones, página Operación.

La tecla Insert no ha perdido del todo su función: pulsada dos veces rápidamente sigue seleccionando, pero se comporta un poco distinto de la barra espaciadora. Tras seleccionar, Insert pasa automáticamente al elemento siguiente, y oye por ejemplo "Documento 1.docx seleccionado, Documento 2.docx". Seleccionar una carpeta con Insert no calcula su tamaño.

Las diferencias entre las dos teclas son pequeñas, y elija la que elija, no se equivocará. Insert es práctica para seleccionar varios archivos seguidos, porque baja sola. La barra espaciadora tiene la ventaja de que se pulsa solo una vez y de que da más fácilmente el tamaño de una carpeta. Es cuestión de costumbre.

### Columnas y detalles

- Alt+1 a Alt+9: las columnas tras el nombre, con el título del encabezado, por ejemplo "Tamaño: 99". Las columnas siguen su orden en Total Commander, así que funcionan en todas las vistas y con sus columnas personalizadas. En la vista Completo: Alt+1 tamaño, Alt+2 fecha y hora, Alt+3 atributos. Una columna que no existe: "No disponible". Pulsado dos veces rápidamente: todos los datos de las columnas del elemento en una ventana de consulta.
- La fila completa del elemento con su posición: la tecla del lector de pantalla y Flecha arriba (Insert+Flecha arriba). Si usa NVDA con la distribución de teclado de portátil: NVDA+L.
- La línea de estado del panel activo (número y tamaño de los seleccionados): con JAWS, Insert+Avance de página; con NVDA, NVDA+Fin (en distribución de portátil NVDA+Mayús+Fin). Con NVDA: Fin es la tecla del bloque de las flechas, no Fin del teclado numérico, porque la tecla NVDA con el Fin numérico es una orden propia de NVDA.
- La línea de estado y el espacio libre del otro panel, por ejemplo para comprobar el destino antes de copiar: con JAWS, Mayús+Insert+Avance de página; con NVDA, NVDA+Mayús+Fin. Con NVDA en distribución de portátil esta orden no tiene tecla por defecto, porque NVDA+Mayús+Fin es allí la línea de estado; asígnele una propia en Preferencias, Gestos de entrada, categoría Total Commander.
- Alt+Mayús+P: el panel activo y su ruta, por ejemplo "Panel izquierdo, c:\Documentos". Pulsado dos veces rápidamente, la ruta se copia al portapapeles.

### Vistas y orden

En Total Commander puede mostrar y ordenar archivos y carpetas de muchas maneras. Todas las opciones y sus atajos están en el menú Ver. Los scripts y el complemento solo se ocupan de que cada elección se pronuncie bien, con los nombres de Commander.

### Árbol de carpetas

Control+F8 muestra el árbol de carpetas en el panel activo. Se mueve por él con las flechas: Flecha derecha abre una rama cerrada y Flecha izquierda cierra una abierta, como en cualquier vista de árbol clásica.

Alt+F10 abre una ventana aparte con el árbol de carpetas. Aquí todas las ramas están abiertas de entrada y no se pueden cerrar; con las flechas oye el nombre de la carpeta y su nivel.

## Pestañas de carpetas

Desde la versión 6.0 (2003) Total Commander tiene también pestañas en sus paneles, como las que conoce desde hace años en los navegadores web y otros programas. Eso amplía mucho las posibilidades: ya no está limitado a dos carpetas, izquierda y derecha, sino que puede tener casi tantas como quiera abiertas en pestañas, lo que es muy práctico para un trabajo más intenso.

Además de todas las órdenes de Commander para pestañas, con los scripts o el complemento puede usar estos atajos:

- Control+1 a Control+9: pasar a la pestaña con ese número. Pulsado dos veces rápidamente: oye también su ruta. Si pulsa Control+4 y solo tiene tres pestañas abiertas, oye "No disponible".
- Control+Tab, Control+Mayús+Tab: pestaña siguiente y anterior, en círculo.
- Alt+Mayús+T: la pestaña abierta, por ejemplo "Pestaña 2 de 3", y su ruta. Pulsado dos veces rápidamente: el menú de pestañas, que Total Commander abre si no solo con el botón derecho del ratón.

Las pestañas bloqueadas se reconocen por el signo * en el nombre, así que no desactive esa opción en la configuración (Pestañas).

Todas las acciones con pestañas (abrir, cerrar, cambiar) se anuncian.

### Lista de pestañas e historial de directorios

Control+Mayús+A abre la lista de pestañas, y Alt+Flecha abajo el historial de directorios. Al abrirse oye "Pestañas" o "Historial de directorios". Las flechas leen el elemento, también cuando es igual al anterior. Intro abre el elemento y Escape cierra la lista.

- Lista de pestañas: el elemento y su posición en su parte, por ejemplo "Documentos, 2 de 4". Al entrar en las pestañas cerradas oye el rótulo de Total Commander "Pestañas cerradas recientemente", y al volver "Pestañas".
- Historial de directorios: la parte superior contiene las carpetas más visitadas, con el número de visitas. La inferior, las recientes. Al pasar de una parte a otra oye "Más visitados" o "Recientes". La posición no se dice, porque el historial es más largo que la ventana.

Retroceso de página y Avance de página saltan entre los grupos de estas listas.

## Controles pequeños

### Búsqueda rápida

La búsqueda rápida, parecida al salto por primera letra en el Explorador de Windows, empieza en cuanto escribe el nombre del elemento que busca. A diferencia del Explorador, donde tiene poco tiempo, aquí se abre un campo de texto y no tiene que darse prisa. Cuantos más caracteres escribe, menos elementos quedan en el panel. Escape cierra el campo de búsqueda, y Flecha arriba y Flecha abajo eligen un resultado. Sale de la lista de resultados por el elemento "..", con Retroceso o con Alt+Flecha izquierda.

### Línea de comandos

Total Commander tiene su propia línea de comandos, para que no tenga que abrir una y otra vez el Símbolo del sistema de Windows o PowerShell. Llega a ella con Flecha izquierda o derecha y escribe o pega órdenes allí.

Alt+F8: el historial de la línea de comandos.

Al entrar en Total Commander y al volver de un diálogo oye solo "Total Commander", no el título completo con el nombre de usuario y el titular de la licencia. La orden habitual de su lector de pantalla para el título de la ventana sigue dando el título completo.

## Diálogos

Gracias a los scripts y al complemento, todos los diálogos (copia, compresión, transferencia FTP y otros) se leen correctamente. Lee un diálogo completo con Insert+B, y el resumen del progreso de una copia con Insert+Avance de página en JAWS o NVDA+Fin en NVDA.

Durante la copia, el traslado o la eliminación, el lector de pantalla dice por sí mismo cada 25 segundos el archivo actual y el porcentaje total.

## Lister (F3)

- Todas las órdenes y resultados se pronuncian.
- Para leer archivos de texto con las flechas, el cursor de texto debe estar activado (F6 lo activa y desactiva).
- La posición en el archivo: Insert+Avance de página en JAWS, NVDA+Fin en NVDA.
- Más y menos agrandan o reducen la letra, con anuncio y sonido; Control+0 recupera el tamaño guardado.

## Guías breves

### Cambio de nombre múltiple

1. En el panel, seleccione los archivos que quiere renombrar.
2. Control+M abre Renombrar seleccionados.
3. En el campo "Máscara: nombre de fichero", escriba la nueva forma del nombre. [N] es el nombre antiguo y [C] un contador; por ejemplo "Vacaciones [C]" da Vacaciones 1, Vacaciones 2, etc.
4. Si hace falta, escriba en los campos "Buscar" y "Cambiar por" lo que hay que sustituir en los nombres.
5. Alt+Mayús+V abre una revisión de todos los nombres antiguos y nuevos. Compruébelos y vuelva con Escape.
6. Vaya con Tab al botón ¡Empezar! y pulse Intro.
7. Si no le convence el resultado, el botón Deshacer recupera los nombres anteriores.

### Sincronizar directorios

1. Abra una carpeta en el panel izquierdo y otra en el derecho.
2. En el menú Comandos, elija Sincronizar directorios.
3. Si lo desea, marque Subdirs, por contenido o Asimétrico.
4. Pulse el botón Comparar.
5. Recorra los resultados con las flechas. Para cada archivo oye lo que le va a pasar, y la barra espaciadora cambia la acción.
6. Alt+Mayús+V abre una revisión: qué se copiará, eliminará u omitirá, con las cifras.
7. El botón Sincronizar abre un diálogo con los sentidos de copia; al confirmarlo empieza la sincronización.

### Comparar el contenido de archivos

1. Ponga el cursor en un archivo del panel izquierdo y en el otro del derecho, o seleccione dos archivos en el mismo panel.
2. En el menú Archivo, elija Comparar por contenido.
3. Oye los dos archivos y el número de diferencias.
4. Los botones Próxima diferencia y Diferencia anterior llevan de una diferencia a otra. Con NVDA: oye la línea del archivo izquierdo y luego la del derecho. Con JAWS: las líneas se oyen solo en el modo Editar, y fuera de él solo la línea de estado, porque allí no se puede saber cuál es la diferencia actual.
5. Alt+Mayús+V abre una revisión de todas las diferencias, con las dos líneas y lo que difiere en la línea.
6. Para copiar líneas de un lado a otro, active Editar, vaya a la línea y cópiela con "Copiar ->" o "Copiar <-". Los cambios se guardan al cerrar la ventana.

## Información del sistema (menú Comandos)

- Con JAWS: Insert+B lee la ventana, y la virtualización de ventana de JAWS (Insert+Alt+W) muestra todos los datos.
- Con NVDA: los datos de la pestaña elegida se leen al abrir y al cambiar de pestaña, línea por línea, y Alt+Mayús+V los muestra en una ventana virtual.

## Limitaciones conocidas

Crear y editar columnas personalizadas aún no es posible, porque la tecla Tab no llega a algunos campos de ese diálogo. Intentaremos resolverlo en una versión posterior.
