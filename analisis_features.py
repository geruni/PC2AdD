import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.feature_selection import f_classif
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import classification_report


# =============================
# 1. CARGA DEL DATASET
# =============================

DATASET_PATH = "results/features_dataset.csv"  # ajusta si está en otra ruta

if not os.path.isfile(DATASET_PATH):
    raise FileNotFoundError(f"No se encontró el archivo: {DATASET_PATH}")

df = pd.read_csv(DATASET_PATH)

print("[INFO] Dataset cargado.")
print("[INFO] Dimensiones:", df.shape)
print("[INFO] Columnas:", df.columns.tolist())


# =============================
# 2. SEPARAR FEATURES Y ETIQUETA
# =============================

# Asumimos que:
# - 'id' identifica el segmento
# - 'clase' es la etiqueta
# Todo lo demás numérico se considera atributo.

if "id" in df.columns:
    df_features = df.drop(columns=["id", "clase"], errors="ignore")
else:
    df_features = df.drop(columns=["clase"], errors="ignore")

y = df["clase"]

# Nos quedamos solo con columnas numéricas por seguridad
X = df_features.select_dtypes(include=[np.number])

print("[INFO] Número de atributos numéricos:", X.shape[1])
print("[INFO] Atributos numéricos:", X.columns.tolist())


# =============================
# 3. DISTRIBUCIONES E HISTOGRAMAS
# =============================

# Seleccionamos algunos atributos clave si existen
candidate_features = [
    "rms",
    "std",
    "mean_abs",
    "kurtosis",
    "percentile_050",
    "percentile_090",
]

selected_for_plots = [f for f in candidate_features if f in X.columns]

if not selected_for_plots:
    # Si por alguna razón no están esos nombres, tomamos las primeras 5 columnas
    selected_for_plots = X.columns[:5].tolist()

print("[INFO] Atributos seleccionados para gráficos univariantes:", selected_for_plots)

# Creamos una carpeta para guardar las figuras
FIG_DIR = "figures"
os.makedirs(FIG_DIR, exist_ok=True)

# Histograma por atributo y clase
for feat in selected_for_plots:
    plt.figure(figsize=(8, 5))
    sns.histplot(data=df, x=feat, hue="clase", kde=True, stat="density", common_norm=False)
    plt.title(f"Distribución de {feat} por clase")
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, f"hist_{feat}.png"))
    plt.close()

# Boxplot por atributo y clase
for feat in selected_for_plots:
    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df, x="clase", y=feat)
    plt.title(f"Boxplot de {feat} por clase")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, f"box_{feat}.png"))
    plt.close()


# =============================
# 4. MATRIZ DE CORRELACIÓN
# =============================

plt.figure(figsize=(10, 8))
corr = X.corr()
sns.heatmap(corr, cmap="coolwarm", center=0)
plt.title("Matriz de correlación entre atributos")
plt.tight_layout()
plt.savefig(os.path.join(FIG_DIR, "correlacion_atributos.png"))
plt.close()


# =============================
# 5. PCA PARA VISUALIZAR SEPARABILIDAD
# =============================

# Estandarizamos las features antes de PCA
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

pca_df = pd.DataFrame({
    "PC1": X_pca[:, 0],
    "PC2": X_pca[:, 1],
    "clase": y,
})

plt.figure(figsize=(8, 6))
sns.scatterplot(data=pca_df, x="PC1", y="PC2", hue="clase", alpha=0.7)
plt.title("PCA (2 componentes principales)")
plt.tight_layout()
plt.savefig(os.path.join(FIG_DIR, "pca_2d.png"))
plt.close()

print("[INFO] Varianza explicada por PC1 y PC2:",
      pca.explained_variance_ratio_[:2])


# =============================
# 6. IMPORTANCIA DE ATRIBUTOS (ANOVA F)
# =============================

# ANOVA F entre cada atributo y la clase
# (requiere que y sea categórica; si no lo es, se convierte)
classes, y_encoded = np.unique(y, return_inverse=True)

F_vals, p_vals = f_classif(X, y_encoded)

anova_df = pd.DataFrame({
    "atributo": X.columns,
    "F_score": F_vals,
    "p_value": p_vals,
})

anova_df = anova_df.sort_values("F_score", ascending=False)

print("\n[INFO] Top 10 atributos según ANOVA F:")
print(anova_df.head(10))

anova_df.to_csv(os.path.join(FIG_DIR, "anova_f_scores.csv"), index=False)


# =============================
# 7. ÁRBOL DE DECISIÓN SIMPLE PARA VER ATRIBUTOS DISCRIMINANTES
# =============================

# Árbol muy simple solo para ver qué atributos usa
tree_clf = DecisionTreeClassifier(
    max_depth=4,  # poco profundo, solo interpretativo
    random_state=42
)
tree_clf.fit(X, y_encoded)

y_pred = tree_clf.predict(X)
print("\n[INFO] Desempeño del árbol de decisión en entrenamiento (solo referencia):")
print(classification_report(y_encoded, y_pred, target_names=classes))

# Importancias de atributos según el árbol
importances = tree_clf.feature_importances_
tree_imp_df = pd.DataFrame({
    "atributo": X.columns,
    "importance": importances,
}).sort_values("importance", ascending=False)

print("\n[INFO] Top 10 atributos según árbol de decisión:")
print(tree_imp_df.head(10))

tree_imp_df.to_csv(os.path.join(FIG_DIR, "tree_feature_importances.csv"), index=False)


print("\n[INFO] Análisis completado. Figuras guardadas en la carpeta:", FIG_DIR)
