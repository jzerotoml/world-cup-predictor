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

Ranking Elo, Calendario, Sedes y Metodología quedan reservados para futuras iteraciones.

Las referencias visuales se incorporarán posteriormente en `docs/design/references/` y deberán utilizarse como guía de implementación.
