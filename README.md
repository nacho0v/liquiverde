# 🌱 Liquiverde – Optimización de Productos Sustentables

Proyecto **fullstack** desarrollado como prueba técnica para el cargo **Software Engineer I**.
Liquiverde permite analizar productos según métricas ambientales, optimizar listas y sugerir **sustituciones más sustentables**.

---
> Proyecto desarrollado y probado en **Windows 11**.


## 🧠 Objetivo del proyecto

Construir una aplicación que:

* Calcule un **sustainability score** para productos
* Sugiera **alternativas más sustentables** dentro de la misma categoría
* Optimice una lista de productos priorizando menor impacto ambiental
* Demuestre buenas prácticas de backend, frontend y testing

---

## 🏗️ Arquitectura

```
liquiverde/
├── backend/ (Django + DRF)
│   ├── api/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── serializers.py
│   │   ├── urls.py
│   │   ├── tests.py
│   │   └── management/commands/seed_products.py
│   └── config/
│       └── settings.py
│
├── frontend/ (React + TypeScript + Vite)
│   ├── src/App.tsx
│   ├── src/App.css
│   └── ...
│
└── README.md
```

---

## ⚙️ Tecnologías utilizadas

### Backend

* Python 3.11
* Django 5
* Django REST Framework
* SQLite (para facilidad de evaluación)

- Las dependencias del backend se encuentran definidas en `requirements.txt`.


### Frontend

* React
* TypeScript
* Vite
* CSS (sin librerías externas)

### Testing

* Django TestCase / APITestCase

---
## 🤖 Uso de IA

Durante el desarrollo del proyecto se utilizó asistencia de IA (ChatGPT) como herramienta de apoyo para:

- Aclarar enfoques técnicos y reglas de negocio
- Validar decisiones de diseño
- Revisar estructuras de código y buenas prácticas
- Apoyo puntual en debugging y redacción de documentación

La lógica principal, implementación final, pruebas, ajustes y decisiones de diseño fueron realizadas y validadas por el autor.



## 📊 Modelo de datos

### Product

Cada producto contiene métricas ambientales con valores entre **0 y 100**:

* `carbon_footprint`
* `water_usage`
* `recyclability`

### Sustainability Score

La puntuación se calcula como:

```
((100 - carbon_footprint) + (100 - water_usage) + recyclability) / 3
```

* **Mayor score = menor impacto ambiental**

---

## 🔌 Endpoints principales

| Método | Endpoint                   | Descripción                    |
| ------ | -------------------------- | ------------------------------ |
| GET    | `/api/products/`           | Lista de productos             |
| POST   | `/api/products/create/`    | Crear producto (admin)         |
| GET    | `/api/substitutions/<id>/` | Sustituciones más sustentables |
| POST   | `/api/optimize/`           | Optimiza lista de productos    |
| GET    | `/api/health/`             | Health check                   |

---

## 🌿 Sustituciones sustentables

Un producto **solo puede ser sustituido** por otro que:

* Sea de la **misma categoría**
* Tenga un **sustainability score mayor**
* No sea el mismo producto

Si no existen alternativas mejores, el sistema responde:

> `No se encontraron sustituciones más sustentables`

---

## 🔁 Optimización de lista

El endpoint `/optimize/` recibe una lista de IDs y devuelve una versión optimizada, priorizando productos con menor impacto ambiental.

---

## 🧪 Testing

Se implementaron **tests unitarios orientados a reglas de negocio**, no a implementación interna.

### Tests cubiertos

* Creación válida de productos
* Validación de métricas (0–100)
* Sustituciones solo si son más sustentables
* Exclusión de categorías incorrectas
* Caso borde sin sustituciones

### Ejecutar tests

```bash
python manage.py test
```

Actualmente el proyecto cuenta con **6 tests pasando correctamente**.

---

## 🌱 Carga de datos de prueba (seed)

Para facilitar la evaluación, el proyecto incluye un **script de carga inicial** con más de 20 productos.

### Ejecutar seed

```bash
python manage.py seed_products
```

Esto permite probar rápidamente sustituciones y optimización sin depender de APIs externas.

---

## 🔐 Administración

La gestión de productos se realiza vía **Django Admin**:

```
/admin
```

Esto evita complejidad innecesaria en el frontend y mantiene el foco en la lógica de negocio.

---

## 🖥️ Frontend

El frontend consume la API y ofrece:

* Visualización de productos
* Badge de impacto ambiental
* Botón de optimización
* Visualización de sustituciones con scroll automático
* Mensajes claros cuando no existen alternativas

---

## ▶️ Cómo ejecutar el proyecto

### Backend

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_products
python manage.py runserver
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

---

## 🧩 Decisiones de diseño

* No se implementó CRUD completo en frontend para mantener el foco en la lógica de optimización y evitar complejidad innecesaria en la UI

* Tests validan **comportamiento**, no fórmulas exactas
* Seed local en lugar de API externa para garantizar reproducibilidad

---

## 🚀 Posibles mejoras futuras

* Persistir optimizaciones por usuario
* Agregar paginación y filtros en el frontend
* Incorporar autenticación JWT
* Mejorar visualización comparativa de impacto ambiental


## 👤 Autor

**Ignacio Vergara**
Analista Programador Computacional

---

