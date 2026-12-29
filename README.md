# Kueri

Aprende ciencia de datos jugando: https://heavyxxx.github.io/Kueri/

Ya se puede jugar **SQL** completo (80 lecciones) y **Python** completo (95 lecciones: básico, intermedio y avanzado con numpy y pandas) y **Estadística** completa (70, con gráficas que se tocan y se mueven), **Excel** completo (70, con una hoja de cálculo de verdad), **Git y terminal** completo (55, con una terminal y un historial que se dibuja) y **Limpieza de datos** completa (70, con tablas que se tocan y pandas) y **Visualización** completa (70, con matplotlib y seaborn que dibujan de verdad) y **Matemáticas** completa (85, con vectores, matrices y curvas que se mueven), **Machine learning** completo (95, con scikit-learn: bosques, grupos, textos y proyectos completos), **Datos y negocio** completo (55, con métricas, experimentos y cómo convencer), **Ingeniería de datos** completa (80, con una base SQLite de verdad dentro de Python) **Nube** completa (55), **Deep learning** completo (80, con un PyTorch que corre en el teléfono), **IA generativa** completa (70, de pedir bien a construir agentes) y **Ética y privacidad** completa (40), con repasos, estrellas y un reto final por nivel.

## Cómo está armado

| Carpeta | Qué es |
|---|---|
| `index.html` | La página y los planetas |
| `app/` | Motores de SQL y de Python, gráficas, sonidos, juego y estilos |
| `contenido/` | Las lecciones: un archivo por nivel y `indice.json`, que dice cuáles existen |
| `herramientas/` | Donde se escriben y se prueban las lecciones |
| `sw.js` | Hace que funcione sin internet |

## Candados

Al empezar solo está abierto SQL. Los demás mundos se abren al terminar el nivel que piden (`pide` en `contenido/indice.json`) o al pasar una prueba.
En **Cielo**, «Abrir todos los mundos» quita los candados después de un aviso y se puede volver a apagar. El avance cuenta igual y no se pierde, aunque un mundo empezado se vuelva a cerrar.
Para revisar contenido sin jugarlo, abre la página con `?pruebas=1`: aparece «Saltar» y nada cambia tu avance.

## Agregar un nivel

1. Se sube su archivo a `contenido/`.
2. Se agrega su renglón a `contenido/indice.json`.

La app lo muestra sola, sin tocar nada más.

## Revisar y preparar una versión

```
cd herramientas
python3 publicar.py          # arma los paquetes y compara todo con SQLite y Python reales
python3 jugar.py 390 844     # juega todos los niveles en un navegador
```

## Avance

Se guarda en el dispositivo de cada persona. Si borra los datos del navegador, se pierde.
