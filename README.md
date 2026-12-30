# Kueri

Aprende ciencia de datos jugando: https://heavyxxx.github.io/Kueri/

Kueri tiene 30 mundos y más de 1,600 lecciones que corren sin internet: SQL, Python, estadística, Excel, Git, visualización, machine learning, ingeniería, nube, IA y más, hasta proyectos completos y un examen final por ruta. El SQL, el Python, las gráficas y la hoja de cálculo corren de verdad dentro del navegador.

## Cómo está armado

| Carpeta | Qué es |
|---|---|
| `index.html` | La página y los planetas |
| `app/` | Motores de SQL y de Python, gráficas, sonidos, juego y estilos |
| `contenido/` | Las lecciones: un archivo por nivel y `indice.json`, que dice cuáles existen |
| `herramientas/` | Donde se escriben y se prueban las lecciones |
| `sw.js` | Hace que funcione sin internet |

## Memoria y repaso
Todos los mundos están abiertos; si a un nivel le conviene otro antes, se dice con un aviso. «¿Ya lo sabes? Pasa el reto final» completa un nivel con máximo 2 fallas.
`app/memoria.js` decide cuándo vuelve cada lección, cambia los datos o los valores de la pregunta (el motor calcula la respuesta) y entrena en el dispositivo un árbol de decisión con las respuestas de la persona.
Pruebas: `node herramientas/probar_memoria.js` y `python3 herramientas/probar_repaso.py 360 740`.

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

## Galaxias nuevas
`herramientas/mundos_nuevos.py` dibuja los planetas de la cuarta galaxia en adelante, los pone en `index.html`, registra sus niveles y cuenta los números de la portada. Un mundo aparece solo cuando sus tres paquetes existen.
`dibujos_nuevos.py` tiene los paisajes de sus caminos y `fondo.py` agrega las explicaciones de «Entender mejor» desde `textos/fondo*.txt`.
