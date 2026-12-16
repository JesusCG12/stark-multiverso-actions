# Operación Multiverso - STARK-CI

[![STARK - Control del Multiverso](https://github.com/JesusCG12/stark-multiverso-actions/actions/workflows/stark-ci.yml/badge.svg)](https://github.com/JesusCG12/stark-multiverso-actions/actions/workflows/stark-ci.yml)
[![STARK DevOps - Ampliación](https://github.com/JesusCG12/stark-multiverso-actions/actions/workflows/stark-devops.yml/badge.svg)](https://github.com/JesusCG12/stark-multiverso-actions/actions/workflows/stark-devops.yml)

## 1. Datos del proyecto

- **Alumno:** Jesus Cuevas (`JesusCG12`)
- **Grupo:** Implantación de Aplicaciones Web
- **Repositorio:** https://github.com/JesusCG12/stark-multiverso-actions
- **Fecha:** 16/12/2026

## 2. Objetivo

Automatizar con GitHub Actions la comprobación de un pequeño sistema en Python que gestiona los héroes de varios universos. Cada cambio que llega a `main`, o que se propone en una Pull Request, se valida, se prueba y genera un informe sin intervención manual. Una regla de protección impide fusionar código que no pase esas comprobaciones.

## 3. Estructura del proyecto

```text
stark-multiverso-actions/
├── .github/workflows/
│   ├── stark-ci.yml        # CI: validación, pruebas e informe
│   └── stark-devops.yml    # Ampliación: matriz, CodeQL, Docker y despliegue
├── heroes/__init__.py
├── tests/
│   ├── __init__.py
│   └── test_multiverso.py  # 12 pruebas unitarias
├── multiverso.py           # Datos y funciones del multiverso
├── generar_informe.py      # Genera informe_multiverso.txt
├── Dockerfile              # Imagen del sistema (las pruebas se ejecutan al construirla)
├── .dockerignore
├── .gitignore
└── README.md
```

```bash
python multiverso.py                       # ejecutar
python -m unittest discover -s tests -v    # probar
docker run --rm ghcr.io/jesuscg12/stark-multiverso:latest
```

## 4. GitHub Actions

### 4.1. ¿Qué es un workflow?

Es un proceso automático definido en un archivo YAML dentro de `.github/workflows/`. Indica **cuándo** se ejecuta (`on`), con qué **permisos** (`permissions`) y qué **jobs** realiza. Cada job corre en una máquina virtual (`runs-on`) y está formado por **steps**, que usan acciones ya hechas (`uses`) o ejecutan comandos (`run`).

### 4.2. Eventos utilizados

- **push:** cada commit que llega a `main` (normalmente al fusionar una PR) lanza los workflows.
- **pull_request:** al abrir o actualizar una PR hacia `main` se comprueban los cambios antes de fusionarlos; el resultado aparece en la propia PR.
- **workflow_dispatch:** permite lanzar el workflow a mano desde la pestaña Actions con *Run workflow*.

### 4.3. Jobs implementados

**`stark-ci.yml` — STARK - Control del Multiverso**

| Job | Descripción |
|---|---|
| Validar sintaxis Python | `py_compile` sobre `multiverso.py` y `generar_informe.py` |
| Ejecutar pruebas unitarias | `python -m unittest discover -s tests -v` |
| Generar informe del multiverso | `needs` los dos anteriores; genera el informe y lo sube como artefacto |

**`stark-devops.yml` — STARK DevOps - Ampliación**

| Job | Descripción |
|---|---|
| Pruebas `<os>` / Python `<versión>` | Matriz de 6 combinaciones: Ubuntu y Windows × Python 3.11, 3.12 y 3.13 |
| Análisis de seguridad (CodeQL) | Análisis estático de seguridad del código Python |
| Construir y publicar imagen Docker | Construye la imagen y, en `main`, la publica en `ghcr.io/jesuscg12/stark-multiverso` |
| Despliegue en entorno de pruebas | En `main`: descarga la imagen, arranca el contenedor en el entorno `pruebas` y verifica su salida |

`main` está protegida por el ruleset **Proteger main - STARK-CI**, que exige Pull Request y los checks *Validar sintaxis Python* y *Ejecutar pruebas unitarias*, y bloquea los *force push* y el borrado de la rama.

## 5. Pruebas automatizadas

- **Número de pruebas:** 12
- **Descripción de las pruebas:**
  - Originales: `test_contar_heroes`, `test_obtener_heroes`, `test_agregar_heroe`, `test_evitar_duplicados`, `test_universo_inexistente`.
  - Universos: `test_universo_spiderman` (Tierra-120703), `test_universo_asgard`, `test_universo_aracnida`, `test_universo_mistica`.
  - Reto individual: `test_transferir_heroe` (normal), `test_transferir_heroe_ya_presente` (caso límite), `test_transferir_heroe_inexistente` (situación incorrecta).
  - `setUp()` restaura el diccionario antes de cada prueba.
- **Resultado final:** `Ran 12 tests ... OK` en local y en las 6 combinaciones de la matriz.

## 6. Error provocado

- **¿Qué archivo se modificó?** `multiverso.py`, en la rama `feature/ultron`.
- **¿Qué error se introdujo?** `contar_heroes()` devolvía `len(...) + 1`.
- **¿Cómo se detectó?** Al abrir la [PR #1](https://github.com/JesusCG12/stark-multiverso-actions/pull/1), el job de pruebas falló: `test_contar_heroes` y `test_evitar_duplicados` dieron `AssertionError: 4 != 3` y el paso terminó con `Process completed with exit code 1`.
- **¿Cómo se solucionó?** Se quitó el `+ 1` en la misma rama, se repitieron las pruebas en local y el nuevo push hizo que la PR pasara a verde antes de fusionarla.

En la parte colaborativa se repitió el ciclo con el **error de Doctor Strange** ([PR #5](https://github.com/JesusCG12/stark-multiverso-actions/pull/5)): se eliminó la comprobación de duplicados de `agregar_heroe()`, `test_evitar_duplicados` lo detectó, se diagnosticó con el log, se restauró la comprobación y la PR se fusionó en verde.

Las capturas de las ejecuciones fallidas y corregidas están en la memoria de entrega de la práctica.

## 7. Pull Requests

- **Ramas creadas:** `feature/ultron`, `feature/universo-spiderman`, `feature/thor`, `feature/spiderman`, `feature/strange`, `feature/transferir-heroe`, `feature/stark-devops`, `docs/memoria-tecnica`.
- **Pull Requests realizadas:**

| PR | Autor simulado | Contenido | Resultado |
|---|---|---|---|
| [#1](https://github.com/JesusCG12/stark-multiverso-actions/pull/1) | Jesus Cuevas | Ultron rompe `contar_heroes()` | ❌ → corregido → ✅ fusionada |
| [#2](https://github.com/JesusCG12/stark-multiverso-actions/pull/2) | Jesus Cuevas | Universo Tierra-120703 | ❌ (`setUp`) → corregido → ✅ fusionada |
| [#3](https://github.com/JesusCG12/stark-multiverso-actions/pull/3) | Jesus Cuevas (A) | Tierra-Asgard, revisada por Jesus2 | ✅ fusionada |
| [#4](https://github.com/JesusCG12/stark-multiverso-actions/pull/4) | Jesus2 (B) | Tierra-Arácnida, revisada por Jesus3 | Conflicto → resuelto → ✅ fusionada |
| [#5](https://github.com/JesusCG12/stark-multiverso-actions/pull/5) | Jesus3 (C) | Tierra-Mística + error de Strange, revisada por Jesus Cuevas | ❌ → corregido + conflicto resuelto → ✅ fusionada |
| [#6](https://github.com/JesusCG12/stark-multiverso-actions/pull/6) | Jesus Cuevas | Reto individual `transferir_heroe()` | ✅ fusionada |
| [#7](https://github.com/JesusCG12/stark-multiverso-actions/pull/7) | Jesus Cuevas | Ampliación DevOps | ✅ fusionada |

- **Conflictos encontrados:** en las PR #4 y #5, porque las tres ramas del equipo añadían una entrada al final del diccionario `universos`, de `setUp()` y del archivo de pruebas. Se resolvieron en local con `git merge origin/main`, conservando todas las entradas (con la coma correspondiente) y repitiendo las pruebas antes de subir.

## 8. Artefactos

- **Nombre del artefacto:** `informe-stark-multiverso`
- **Contenido:** `informe_multiverso.txt`, con la fecha UTC, cada universo, sus héroes y el total por universo.
- **¿Para qué sirve?** Para guardar un resultado generado por la automatización (un informe, un binario, un paquete...) junto a la ejecución, sin meterlo en el historial de Git. Se descarga desde la página de la ejecución y se conserva 7 días.

## 9. Reto individual

- **Función implementada:** `transferir_heroe(origen, destino, heroe)`. Traslada un héroe entre universos sin duplicarlo en el destino. Devuelve `False` sin modificar nada si algún universo no existe o el héroe no está en el origen.
- **Pruebas creadas:** `test_transferir_heroe` (normal), `test_transferir_heroe_ya_presente` (caso límite) y `test_transferir_heroe_inexistente` (situación incorrecta).
- **Resultado del workflow:** los 3 checks en verde en la [PR #6](https://github.com/JesusCG12/stark-multiverso-actions/pull/6) y 12 pruebas superadas.

## 10. Conclusiones

**¿Qué he aprendido?** A convertir las pruebas en una condición obligatoria para integrar código: el workflow las ejecuta solo en cada PR y el ruleset impide fusionar si fallan. También a leer los logs de Actions para ir directamente al origen de un fallo, y a coordinar varias ramas que tocan el mismo archivo.

**¿Qué dificultades he encontrado?** Los conflictos al integrar las ramas del equipo, que exigen entender el código y volver a probar. El error de Strange, escondido en una función distinta de la que anunciaba la PR. Y detalles del entorno: confirmar la identidad en GitHub para crear el ruleset, y los finales de línea en Windows.

**¿Cómo utilizaría GitHub Actions en un proyecto real?** Con `main` protegida desde el principio, matriz de versiones y sistemas, análisis de seguridad en cada PR, construcción de la imagen Docker en cada cambio y despliegue automático a un entorno de pruebas. El paso a producción quedaría detrás de una aprobación manual.
