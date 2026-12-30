# Codex Economy

**Haz más con la misma suscripción de Codex.**

[![Pruebas sin conexión](https://github.com/TheNayek/Codex-Economy/actions/workflows/ci.yml/badge.svg)](https://github.com/TheNayek/Codex-Economy/actions/workflows/ci.yml)
[![Licencia MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[English](README.md)

¿Para qué usar el mismo modelo y el mismo nivel de razonamiento para actualizar diez enlaces y para averiguar por qué se pierden datos al guardar?

Codex Economy te ayuda a decidir dónde merece la pena gastar cuota. Instala cinco perfiles para elegir modelo y esfuerzo según la tarea, y da a Codex pautas para decidir cuándo delegar. La idea es terminar más trabajo sin perder calidad, contando también lo que cuesta revisar y corregir.

## Copia esto en Codex

Necesitas Git y Python 3.11 o posterior. Si prefieres ver los cambios antes de instalarlos, puedes pedirle solo el plan.

```text
Instala Codex Economy siguiendo esta guía:
https://github.com/TheNayek/Codex-Economy/blob/main/INSTALL.md

Comprueba qué modelos y niveles de razonamiento tengo disponibles.
Adapta los cinco perfiles a mi cuenta. Conserva mi modelo predeterminado,
mis permisos, mis integraciones y el resto de mis preferencias.
Aplica y verifica los cambios. Dime qué perfil usar en mi próxima tarea,
cómo seleccionarlo y cómo deshacer la instalación.
```

La instalación conserva el modelo de la sesión en curso. Abre una tarea nueva para cargar los roles. En la terminal puedes empezar con `codex --profile DIRECT`. En la aplicación de escritorio, elige el modelo y el nivel de razonamiento correspondientes en el selector del chat.

## ¿Qué perfil elijo?

| Lo que vas a hacer | Perfil | Configuración de ejemplo |
| --- | --- | --- |
| Actualizar diez enlaces y comprobar que funcionan | **DIRECT** | Luna · alto |
| Añadir un filtro a una pantalla y cubrirlo con pruebas | **DEFAULT** | Sol 6.1 · alto |
| Seguir con una migración cuyos pasos ya están claros | **CONTINUITY** | Sol 6.1 · medio |
| Decidir si un cambio pequeño rompe la compatibilidad | **QUICK** | Astra · bajo |
| Investigar una pérdida de datos que cuesta reproducir | **DEEP** | Astra · alto |

Estos son los [ajustes incluidos](manifest.json). Tu configuración puede variar según los modelos disponibles. Tú eliges el perfil al empezar. Las [pautas de trabajo](policy.md) orientan a Codex durante la tarea.

Para los diez enlaces, basta con cambiarlos y comprobarlos. Si se pierden datos, puede compensar dedicar más razonamiento desde el principio. Repetir tres veces una solución que falla también consume cuota.

## ¿Cómo sé si me compensa?

[Compara tareas parecidas](docs/MEASURING.md#a-small-comparison-you-can-reproduce) con los mismos criterios de aceptación. Cuenta los reintentos, la revisión y las correcciones hasta que el resultado funcione. El ahorro depende de tu trabajo y de tu plan.

Si quieres ver qué parte del consumo registrado corresponde a los subagentes, ejecuta esta demo opcional desde la carpeta del proyecto. Usa datos ficticios y funciona sin conexión, sin instalar perfiles ni llamar a modelos.

```sh
python observe.py --demo
```

Para revisar un hilo real, sustituye `THREAD_ID` por su identificador y ajusta la ruta si hace falta.

```sh
python observe.py --home "$HOME/.codex" --root THREAD_ID --summary
```

El informe abarca todo el hilo y sus subagentes. Puede faltar información. Los tokens registrados por sí solos no indican cuánta cuota has ahorrado. Mantén en privado los registros y el diagnóstico detallado.

[Instalación y reversión](INSTALL.md) · [Compatibilidad](docs/COMPATIBILITY.md) · [Contribuir](CONTRIBUTING.md) · [Seguridad](SECURITY.md) · [Cambios](CHANGELOG.md)

Proyecto independiente, sin afiliación con OpenAI.
