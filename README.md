#Reto 19 - Validar Url Basica

## Descripción

Este reto consiste en crear una función que valide si una cadena de texto es una URL válida de forma básica.

## Requisitos

- La función debe recibir una cadena y retornar `true` si es una URL válida, `false` en caso contrario.
- No se permite el uso de librerías externas para la validación.

## Ejemplo de uso

```js
validarUrl("https://www.ejemplo.com"); // true
validarUrl("ftp://archivo.com"); // true
validarUrl("no-es-url"); // false
```

## Sugerencias

- Considera los esquemas más comunes: `http`, `https`, `ftp`.
- Verifica que la URL tenga al menos un punto y un dominio válido.

## Autor

Adrián
