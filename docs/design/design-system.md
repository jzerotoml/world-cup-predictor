# Design System — World Cup Predictor 2026

## 1. Dirección visual

- Estética deportiva editorial, moderna, elegante y minimalista.
- Identidad visual independiente de la marca oficial de FIFA.
- Composiciones asimétricas, jerarquía tipográfica clara y espacios amplios.
- Evitar degradados decorativos, sombras excesivas, bordes innecesarios y tarjetas excesivamente redondeadas.

## 2. Paleta de colores

| Token | Color | Uso |
| --- | --- | --- |
| Primary | `#000000` | Fondos oscuros y texto principal |
| Secondary | `#FFFFFF` | Fondos claros y texto invertido |
| Accent | `#C6A76D` | Botones principales, estados activos y hover |
| Surface | `#F5F5F5` | Superficies secundarias |
| Muted | `#737373` | Texto secundario sobre fondos claros |
| Border | `#E5E5E5` | Separadores discretos |

Los colores deben centralizarse mediante variables CSS.

## 3. Tipografía

- Sans-serif moderna.
- Titulares grandes, contundentes y de inspiración editorial deportiva.
- Texto secundario legible y discreto.
- Evitar dependencias externas innecesarias.
- La familia tipográfica definitiva queda pendiente de aprobación.

## 4. Componentes globales

### Navbar

- Fondo blanco y texto negro.
- Identidad gráfica propia.
- Indicador dorado para la página activa.
- Hover dorado.
- Navegación responsive.

### Footer

- Fondo blanco y texto negro.
- Iconos negros con hover dorado.
- Identificación como proyecto independiente.
- Sin atribuciones de copyright a FIFA.

### Interacciones

- Transiciones de aproximadamente 200 ms.
- Estados `hover`, `focus-visible` y `disabled` diferenciados.
- Respetar las preferencias de movimiento reducido del usuario.

## 5. Home

- Hero con fondo negro.
- Composición asimétrica.
- Titular, descripción y CTA a la izquierda.
- Balón tridimensional estático a la derecha, con geometría original y detalles matemáticos decorativos.
- Acentos dorados.
- Eliminar el video de fondo.
- Utilizar una imagen optimizada en WebP o AVIF.
- Sección de funcionalidades blanca, organizada en cuatro columnas en escritorio.
- Iconos y encabezados negros con hover dorado.

## 6. Simulador

- Mantener la identidad visual del Home.
- Hero oscuro dividido visualmente entre las dos selecciones.
- Banderas nacionales como fondos con máscara oscura para garantizar legibilidad.
- Nombres de las selecciones y elemento VS central.
- Selectores de equipos y botón principal de simulación.
- Sección de resultados sobre fondo blanco.
- Marcador destacado con las banderas correspondientes.
- Barra segmentada de probabilidades de victoria, empate y derrota.
- Estados de carga, error y selección inicial.
- No modificar los cálculos ni los contratos API existentes.

## 7. Responsive y accesibilidad

- Adaptación a escritorio, tablet y móvil.
- CSS Grid y Flexbox como mecanismos principales de layout.
- Contraste accesible.
- Navegación mediante teclado.
- HTML semántico.
- Recursos gráficos optimizados.

## 8. Alcance

Esta iteración comprende únicamente el Home, el Simulador y los componentes globales.

La navegación de v1.0.0 comprende únicamente Inicio y Predictor. Metodología aparece como opción no interactiva marcada como “Próximamente”. Ranking Elo, Calendario y Sedes no forman parte de la interfaz actual.

Las referencias visuales se incorporarán posteriormente en `docs/design/references/` y deberán utilizarse como guía de implementación.

## 9. Implementación CSS

El sistema se carga sin `@import`, mediante enlaces explícitos en `templates/base.html`, en este orden:

1. `static/css/styles.css`: punto de entrada documentado y compatibilidad del sistema.
2. `static/css/tokens.css`: tokens semánticos de color, tipografía, espaciado, dimensiones y transiciones.
3. `static/css/base.css`: reset, estilos fundamentales y utilidades de accesibilidad.
4. `static/css/layout.css`: estructuras compartidas y distribución responsive de header y footer.
5. `static/css/components.css`: navbar, marca, botones, eyebrow y componentes compartidos.
6. `static/css/home.css` o `static/css/predictions.css`: estilos específicos de cada página.

Esta carga explícita preserva el orden de cascada sin cadenas de `@import` y permite que Flask sirva cada recurso directamente.

### Tokens actuales

Los tokens globales se definen en `tokens.css`:

| Token | Valor |
| --- | --- |
| `--color-primary` | `#000000` |
| `--color-secondary` | `#FFFFFF` |
| `--color-accent` | `#C6A76D` |
| `--color-surface` | `#F5F5F5` |
| `--color-muted` | `#737373` |
| `--color-border` | `#E5E5E5` |
| `--color-probability-a` | `#328EE5` |
| `--color-probability-draw` | `#A9ADB3` |
| `--color-probability-b` | `#D93636` |
| `--color-probability-a-text` | `#237EDB` |
| `--color-probability-draw-text` | `#73777D` |
| `--color-probability-b-text` | `#D63232` |

Los colores de probabilidades deben reutilizar estos tokens y no declarar valores hexadecimales directamente en las páginas.

### Convenciones

- Los componentes compartidos utilizan nombres descriptivos con kebab-case, por ejemplo `.site-header`, `.site-navigation` y `.button--primary`.
- Los estilos específicos de una página se mantienen en su hoja correspondiente y no deben duplicarse en `styles.css`.
- Los tokens semánticos se prefieren sobre valores directos para colores, espaciado y transiciones.
- Las nuevas páginas deben extender `templates/base.html`, reutilizar los componentes compartidos e incluir una hoja CSS específica solo para sus reglas propias.
- Los estilos responsive deben añadirse en el módulo responsable del componente o layout, manteniendo la cascada explícita.
- Toda nueva interacción debe incluir estados `hover`, `focus-visible`, `disabled` cuando corresponda y soporte para `prefers-reduced-motion`.

### Navegación v1.0.0

La navegación compartida se encuentra en `templates/components/navbar.html` y `footer.html`. Solo Inicio y Predictor son enlaces funcionales; Metodología permanece como marcador no interactivo hasta que exista una ruta autorizada. El menú móvil se controla con `.nav-toggle`, `aria-expanded` y `aria-controls`; se puede cerrar con Escape, clic fuera o activando nuevamente el botón. Los enlaces permanecen fuera del orden de tabulación mientras el menú móvil está cerrado.

El navbar utiliza `position: sticky` con `top: 0`, fondo blanco opaco y `z-index: 100` para permanecer visible durante el desplazamiento sin superponerse incorrectamente con el contenido. El menú móvil conserva su panel desplegable por debajo del header.
