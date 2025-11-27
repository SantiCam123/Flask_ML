# 🚢 Flask + Random Forest — Predicción de Supervivencia en el Titanic

Aplicación web en **Flask** que carga un modelo de **Random Forest** (entrenado con **scikit-learn**) para predecir si una persona **hubiera sobrevivido** al Titanic a partir de **age**, **sex** y **class**.  
El modelo y los datos se gestionan con **Pandas** y se serializa con **pickle**.

---

## 🧠 Descripción rápida

- **Entrada**: `age` (numérico), `sex` (`male`/`female`), `class` (`1st`/`2nd`/`3rd`).  
- **Salida**: Predicción binaria (`0 = no sobrevive`, `1 = sobrevive`) y probabilidad asociada.  
- **Stack**: Flask · scikit-learn · pandas · pickle.

---

## 🏗️ Arquitectura (resumen)

1. `train.py` prepara datos, entrena un **RandomForestClassifier** y guarda `model.pkl`.
2. `app.py` inicia **Flask**, carga `model.pkl` y expone:
   - **UI** con formulario HTML (GET/POST).
   - **API REST** `POST /predict` para consumo programático (JSON).
3. `static/` y `templates/` sirven assets y vistas.

---

## 📦 Requisitos

- Python 3.10+  
- pip / conda
- Paquetes:
  - `flask`
  - `scikit-learn`
  - `pandas`
  - `numpy`
  - `gunicorn` 
  
Instalación rápida:

```bash
# conda (opcional)
conda create -n titanic_rf python=3.11 -y
conda activate titanic_rf

# pip
pip install -r requirements.txt