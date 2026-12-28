# Kueri

Aprende ciencia de datos jugando. Esta versión trae SQL básico completo: 25 lecciones, 4 repasos y un reto final.

## Publicarla en GitHub Pages

1. Crea un repositorio público en GitHub, por ejemplo `kueri`.
2. Sube **todo el contenido de esta carpeta** a la raíz del repositorio.
3. Entra a **Settings > Pages**.
4. En **Source** elige **Deploy from a branch**, la rama `main` y la carpeta `/ (root)`. Guarda.
5. Espera unos minutos. Tu app queda en `https://TU-USUARIO.github.io/kueri/`.

## Instalarla en el teléfono

- **Android:** abre la dirección en Chrome. En **Cielo** aparece "Instalar Kueri en este dispositivo".
- **iPhone:** ábrela en Safari, toca Compartir y luego Agregar a inicio.

Ábrela una vez con internet. Después funciona sin conexión.

## Archivos

| Archivo | Qué es |
|---|---|
| `index.html` | La app completa, lista para publicarse |
| `manifest.webmanifest` | Nombre, iconos y colores al instalarla |
| `sw.js` | Hace que funcione sin internet |
| `iconos/` | Iconos de la app |
| `fuente/` | Motor de SQL, lecciones y estilos por separado, para seguir trabajando |

Los archivos de `fuente/` ya están incluidos dentro de `index.html`. Cambiarlos ahí no modifica la app por sí solo.

## Actualizarla

Sube el nuevo `index.html` y cambia `VERSION` en `sw.js`.

## Avance

Se guarda en el dispositivo de cada persona. Si borra los datos del navegador, se pierde.
