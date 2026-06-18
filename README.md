# Scripts en Python

Este proyecto incluye dos programas de consola:

- Contador de palabras: valida una frase de hasta 4 palabras, cuenta palabras y caracteres.
- Juego del ahorcado: permite adivinar una palabra letra por letra.

## 1) Contador de palabras

Archivo: `main.py`

### Que hace

- Solicita una frase al usuario.
- Rechaza entradas vacias.
- Valida que la frase tenga como maximo 4 palabras.
- Muestra:
	- Cantidad de palabras.
	- Caracteres con espacios.
	- Caracteres sin espacios.

### Ejecutar

```bash
python main.py
```

## 2) Juego del ahorcado

Archivo: `ahorcado.py`

### Que hace

- Selecciona una palabra aleatoria de una lista interna.
- Muestra el estado del ahorcado en ASCII segun errores.
- Permite ingresar letras una por una.
- Finaliza al ganar, perder o escribir SALIR.

### Ejecutar

```bash
python ahorcado.py
```
