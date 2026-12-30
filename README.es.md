# Codex Economy

**Consulta el consumo de tokens de un hilo de Codex y sus subagentes sin contar dos veces el historial heredado.**

[![Pruebas sin conexión](https://github.com/TheNayek/Codex-Economy/actions/workflows/ci.yml/badge.svg)](https://github.com/TheNayek/Codex-Economy/actions/workflows/ci.yml)
[![Licencia MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[English](README.md)

Cuando delegas trabajo en Codex, el registro de un subagente puede incluir respuestas anteriores del hilo principal. Esta herramienta local de Python agrupa las respuestas por hilo para que veas qué consumo añadió la delegación.

## Pruébalo en un minuto

Descarga el código y abre la carpeta del proyecto. Ejecuta el ejemplo sin conexión con Python 3.11 o posterior. No necesitas cuenta, clave de API ni instalar paquetes.

```sh
python observe.py --demo
```

```text
SYNTHETIC DEMO
Scope       Threads   Turns   Responses   Reported tokens
Root              1       2           2             1,200
Subagents         1       1           1             1,800
Observed tokens: 3,000
Recorded responses only. Missing data is unknown. No quota or savings estimate.
```

**¿Por qué 3.000 en vez de 3.800?** El hilo principal registró 800 tokens de preparación y 400 de revisión. El registro del subagente repite los 800 iniciales y añade 1.800 propios. Cada respuesta se cuenta una sola vez. [Hilo principal](examples/root.jsonl) · [Subagente](examples/worker.jsonl) · [Reglas del cálculo](docs/MEASURING.md#inspect-a-local-task)

## Consulta tu propio hilo

Copia el identificador de la sesión de Codex o del nombre de su archivo de registro local. Sustituye `THREAD_ID` en el comando y ajusta la ruta si utilizas otro directorio de Codex.

```sh
python observe.py --home "$HOME/.codex" --root THREAD_ID --summary
```

El informe lee los registros locales del hilo y sus descendientes, incluidos los reintentos. No llama a modelos ni cambia perfiles. El resumen solo muestra cifras y etiquetas fijas. Mantén en privado el diagnóstico detallado de `--json`.

Un guion indica que falta un total utilizable. Algunas ausencias pueden pasar inadvertidas. Si ves «Partial evidence», el informe solo suma los tokens que ha podido atribuir. El recuento por sí solo no demuestra que delegar ahorre cuota o mejore la calidad.

## Compatibilidad y pruebas

El observador depende de los formatos locales de Codex. [Comprueba la compatibilidad](docs/COMPATIBILITY.md) antes de interpretar el informe. Para ejecutar las pruebas sin conexión solo necesitas Python.

```sh
python -m unittest discover -s tests -q
python economy.py self-test
```

## Perfiles opcionales

Puedes instalar cinco perfiles de modelo y siete roles. Consulta la [guía de instalación y reversión](INSTALL.md) antes de modificar tu configuración. El observador funciona sin estos perfiles.

## Ayuda a mejorar la atribución

¿Falta una respuesta o se ha contado dos veces? [Comparte un ejemplo ficticio](CONTRIBUTING.md) con la versión del cliente, el resultado esperado y el observado. Mantén en privado los registros reales.

[Historial de cambios](CHANGELOG.md) · [Seguridad](SECURITY.md) · [Licencia MIT](LICENSE)

Proyecto independiente, sin afiliación con OpenAI.
