# Unsupervised Learning Algorithms

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-05F8ED0F9D1E98ED`
> Repository: HackTricks-wiki/hacktricks
> Original path: src/AI/AI-Unsupervised-Learning-Algorithms.md
> Source: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-Unsupervised-Learning-Algorithms.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Unsupervised learning is a type of machine learning where the model is trained on data without labeled responses. The goal is to find patterns, structures, or relationships within the data. Unlike supervised learning, where the model learns from labeled examples, unsupervised learning algorithms work with unlabeled data. Unsupervised learning is often used for tasks such as clustering, dimensionality reduction, and anomaly detection. It can help discover hidden patterns in data, group similar items together, or reduce the complexity of the data while preserving its essential features.

## Concept

PCA is a technique for dimensionality reduction that finds a new set of orthogonal axes (principal components) which capture the maximum variance in the data. In simple terms, PCA rotates and projects the data onto a new coordinate system such that the first principal component (PC1) explains the largest possible variance, the second PC (PC2) explains the largest variance orthogonal to PC1, and so on. Mathematically, PCA computes the eigenvectors of the data’s covariance matrix – these eigenvectors are the principal component directions, and the corresponding eigenvalues indicate the amount of variance explained by each. It is often used for feature extraction, visualization, and noise reduc

## Objective

Reproduce the documented solution for Unsupervised Learning Algorithms and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Assumptions and Limitations

## Tools

python, file

## Phases

### analysis: Assumptions and Limitations

K-Means assumes that clusters are spherical and equally sized, which may not hold true for all datasets. It is sensitive to the initial placement of centroids and can converge to local minima. Additionally, K-Means is not suitable for datasets with varying densities or non-globular shapes and features with different scales. Preprocessing steps like normalization or standardization may be necessary to ensure that all features contribute equally to the distance calculations. Example -- Clustering

```python
import numpy as np
from sklearn.cluster import KMeans

# Simulate synthetic network traffic data (e.g., [duration, bytes]).
# Three normal clusters and one small attack cluster.
rng = np.random.RandomState(42)
normal1 = rng.normal(loc=[50, 500], scale=[10, 100], size=(500, 2))   # Cluster 1
normal2 = rng.normal(loc=[60, 1500], scale=[8, 200], size=(500, 2))   # Cluster 2
normal3 = rng.normal(loc=[70, 3000], scale=[5, 300], size=(500, 2))   # Cluster 3
attack = rng.normal(loc=[200, 800], scale=[5, 50], size=(50, 2))      # Small attack cluster

X = np.vstack([normal1, normal2, normal3, attack])
# Run K-Means clustering into 4 clusters (we expect it to find the 4 groups)
kmeans = KMeans(n_clusters=4, random_state=0, n_init=10)
labels = kmeans.fit_predict(X)

# Analyze resulting clusters
clusters, counts = np.unique(labels, return_counts=True)
print(f"Cluster labels: {clusters}")
print(f"Cluster sizes: {counts}")
print("Cluster centers (duration, bytes):")
for idx, center in enumerate(kmeans.cluster_centers_):
    print(f"  Cluster {idx}: {center}")
```

### analysis: Assumptions and Limitations

Hierarchical clustering does not assume a particular cluster shape and can capture nested clusters. It’s useful for discovering taxonomy or relations among groups (e.g., grouping malware by family subgroups). It’s deterministic (no random initialization issues). A key advantage is the dendrogram, which provides insight into the data’s clustering structure at all scales – security analysts can decide an appropriate cutoff to identify meaningful clusters. However, it is computationally expensive (

```python
from sklearn.cluster import AgglomerativeClustering
from scipy.cluster.hierarchy import linkage, dendrogram

# Perform agglomerative clustering (bottom-up) on the data
agg = AgglomerativeClustering(n_clusters=None, distance_threshold=0, linkage='ward')
# distance_threshold=0 gives the full tree without cutting (we can cut manually)
agg.fit(X)

print(f"Number of merge steps: {agg.n_clusters_ - 1}")  # should equal number of points - 1
# Create a dendrogram using SciPy for visualization (optional)
Z = linkage(X, method='ward')
# Normally, you would plot the dendrogram. Here we'll just compute cluster labels for a chosen cut:
clusters_3 = AgglomerativeClustering(n_clusters=3, linkage='ward').fit_predict(X)
print(f"Labels with 3 clusters: {np.unique(clusters_3)}")
print(f"Cluster sizes for 3 clusters: {np.bincount(clusters_3)}")
```

### analysis: Assumptions and Limitations

Assumptions & Strengths:: DBSCAN does not assume spherical clusters – it can find arbitrarily shaped clusters (even chain-like or adjacent clusters). It automatically determines the number of clusters based on data density and can effectively identify outliers as noise. This makes it powerful for real-world data with irregular shapes and noise. It’s robust to outliers (unlike K-Means, which forces them into clusters). It works well when clusters have roughly uniform density. Limitations: DBSCAN’

```python
from sklearn.cluster import DBSCAN

# Generate synthetic data: 2 normal clusters and 5 outlier points
cluster1 = rng.normal(loc=[100, 1000], scale=[5, 100], size=(100, 2))
cluster2 = rng.normal(loc=[120, 2000], scale=[5, 100], size=(100, 2))
outliers = rng.uniform(low=[50, 50], high=[180, 3000], size=(5, 2))  # scattered anomalies
data = np.vstack([cluster1, cluster2, outliers])

# Run DBSCAN with chosen eps and MinPts
eps = 15.0   # radius for neighborhood
min_pts = 5  # minimum neighbors to form a dense region
db = DBSCAN(eps=eps, min_samples=min_pts).fit(data)
labels = db.labels_  # cluster labels (-1 for noise)

# Analyze clusters and noise
num_clusters = len(set(labels) - {-1})
num_noise = np.sum(labels == -1)
print(f"DBSCAN found {num_clusters} clusters and {num_noise} noise points")
print("Cluster labels for first 10 points:", labels[:10])
```

**Expected:** output the number of clusters vs.

### analysis: Assumptions and Limitations

PCA assumes that principal axes of variance are meaningful – it’s a linear method, so it captures linear correlations in data. It’s unsupervised since it uses only the feature covariance. Advantages of PCA include noise reduction (small-variance components often correspond to noise) and decorrelation of features. It is computationally efficient for moderately high dimensions and often a useful preprocessing step for other algorithms (to mitigate curse of dimensionality). One limitation is that P

```python
from sklearn.decomposition import PCA

# Create synthetic 4D data (3 clusters similar to before, but add correlated features)
# Base features: duration, bytes (as before)
base_data = np.vstack([normal1, normal2, normal3])  # 1500 points from earlier normal clusters
# Add two more features correlated with existing ones, e.g. packets = bytes/50 + noise, errors = duration/10 + noise
packets = base_data[:, 1] / 50 + rng.normal(scale=0.5, size=len(base_data))
errors = base_data[:, 0] / 10 + rng.normal(scale=0.5, size=len(base_data))
data_4d = np.column_stack([base_data[:, 0], base_data[:, 1], packets, errors])

# Apply PCA to reduce 4D data to 2D
pca = PCA(n_components=2)
data_2d = pca.fit_transform(data_4d)
print("Explained variance ratio of 2 components:", pca.explained_variance_ratio_)
print("Original shape:", data_4d.shape, "Reduced shape:", data_2d.shape)
# We can examine a few transformed points
print("First 5 data points in PCA space:\n", data_2d[:5])
```

**Expected:** show up in top PCs (since PCA prioritizes variance, not necessarily “interestingness”).

### analysis: Assumptions and Limitations

GMM is a generalization of K-Means that incorporates covariance, so clusters can be ellipsoidal (not just spherical). It handles clusters of different sizes and shapes if covariance is full. Soft clustering is an advantage when cluster boundaries are fuzzy – e.g., in cybersecurity, an event might have traits of multiple attack types; GMM can reflect that uncertainty with probabilities. GMM also provides a probabilistic density estimation of the data, useful for detecting outliers (points with lo

```python
from sklearn.mixture import GaussianMixture

# Fit a GMM with 3 components to the normal traffic data
gmm = GaussianMixture(n_components=3, covariance_type='full', random_state=0)
gmm.fit(base_data)  # using the 1500 normal data points from PCA example

# Print the learned Gaussian parameters
print("GMM means:\n", gmm.means_)
print("GMM covariance matrices:\n", gmm.covariances_)

# Take a sample attack-like point and evaluate it
sample_attack = np.array([[200, 800]])  # an outlier similar to earlier attack cluster
probs = gmm.predict_proba(sample_attack)
log_likelihood = gmm.score_samples(sample_attack)
print("Cluster membership probabilities for sample attack:", probs)
print("Log-likelihood of sample attack under GMM:", log_likelihood)
```

### analysis: Assumptions and Limitations

Advantages: Isolation Forest doesn’t require a distribution assumption; it directly targets isolation. It’s efficient on high-dimensional data and large datasets (linear complexity $O(n\log n)$ for building the forest) since each tree isolates points with only a subset of features and splits. It tends to handle numerical features well and can be faster than distance-based methods which might be $O(n^2)$. It also automatically gives an anomaly score, so you can set a threshold for alerts (or use

```python
from sklearn.ensemble import IsolationForest

# Combine normal and attack test data from autoencoder example
X_test_if = test_data  # (120 x 2 array with 100 normal and 20 attack points)
# Train Isolation Forest (unsupervised) on the test set itself for demo (in practice train on known normal)
iso_forest = IsolationForest(n_estimators=100, contamination=0.15, random_state=0)
iso_forest.fit(X_test_if)
# Predict anomalies (-1 for anomaly, 1 for normal)
preds = iso_forest.predict(X_test_if)
anomaly_scores = iso_forest.decision_function(X_test_if)  # the higher, the more normal
print("Isolation Forest predicted labels (first 20):", preds[:20])
print("Number of anomalies detected:", np.sum(preds == -1))
print("Example anomaly scores (lower means more anomalous):", anomaly_scores[:5])
```

### analysis: Assumptions and Limitations

t-SNE is great for visual discovery of patterns. It can reveal clusters, subclusters, and outliers that other linear methods (like PCA) might not. It has been used in cybersecurity research to visualize complex data like malware behavior profiles or network traffic patterns. Because it preserves local structure, it’s good at showing natural groupings. However, t-SNE is computationally heavier (approximately $O(n^2)$) so it may require sampling for very large datasets. It also has hyperparameters

```python
# 1 ─────────────────────────────────────────────────────────────────────
#    Create synthetic 4-D dataset
#      • Three clusters of “normal” traffic (duration, bytes)
#      • Two correlated features: packets & errors
#      • Five outlier points to simulate suspicious traffic
# ──────────────────────────────────────────────────────────────────────
import numpy as np
import matplotlib.pyplot as plt
from sklearn.manifold import TSNE
from sklearn.preprocessing import StandardScaler

rng = np.random.RandomState(42)

# Base (duration, bytes) clusters
normal1 = rng.normal(loc=[50, 500],  scale=[10, 100], size=(500, 2))
normal2 = rng.normal(loc=[60, 1500], scale=[8,  200], size=(500, 2))
normal3 = rng.normal(loc=[70, 3000], scale=[5,  300], size=(500, 2))

base_data = np.vstack([normal1, normal2, normal3])       # (1500, 2)

# Correlated features
packets = base_data[:, 1] / 50 + rng.normal(scale=0.5, size=len(base_data))
errors  = base_data[:, 0] / 10 + rng.normal(scale=0.5, size=len(base_data))

data_4d = np.column_stack([base_data, packets, errors])  # (1500, 4)

# Outlier / attack points
outliers_4d = np.column_stack([
    rng.normal(250, 1, size=5),     # extreme duration
    rng.normal(1000, 1, size=5),    # moderate bytes
    rng.normal(5, 1, size=5),       # very low packets
    rng.normal(25, 1, size=5)       # high errors
])

data_viz = np.vstack([data_4d, outliers_4d])             # (1505, 4)

# 2 ─────────────────────────────────────────────────────────────────────
#    Standardize features (recommended for t-SNE)
# ──────────────────────────────────────────────────────────────────────
scaler = StandardScaler()
data_scaled = scaler.fit_transform(data_viz)

# 3 ─────────────────────────────────────────────────────────────────────
#    Run t-SNE to project 4-D → 2-D
# ──────────────────────────────────────────────────────────────────────
tsne = TSNE(
    n_components=2,
    perplexity=30,
    learning_rate='auto',
    init='pca',
    random_state=0
)
data_2d = tsne.fit_transform(data_scaled)
print("t-SNE output shape:", data_2d.shape)  # (1505, 2)

# 4 ─────────────────────────────────────────────────────────────────────
#    Visualize: normal traffic vs. outliers
# ──────────────────────────────────────────────────────────────────────
plt.figure(figsize=(8, 6))
plt.scatter(
    data_2d[:-5, 0], data_2d[:-5, 1],
    label="Normal traffic",
    alpha=0.6,
    s=10
)
plt.scatter(
    data_2d[-5:, 0], data_2d[-5:, 1],
    label="Outliers / attacks",
    alpha=0.9,
    s=40,
    marker="X",
    edgecolor='k'
)

plt.title("t-SNE Projection of Synthetic Network Traffic")
plt.xlabel("t-SNE component 1")
plt.ylabel("t-SNE component 2")
plt.legend()
plt.tight_layout()
plt.show()
```

**Expected:** reveal clusters, subclusters, and outliers that other linear methods (like PCA) might not.

### recon: HDBSCAN (Hierarchical Density-Based Spatial Clustering of Applications with Noise)

HDBSCAN is an extension of DBSCAN that removes the need to pick a single global eps value and is able to recover clusters of different density by building a hierarchy of density-connected components and then condensing it. Compared with vanilla DBSCAN it usually extracts more intuitive clusters when some clusters are dense and others are sparse, has only one real hyper-parameter (min_cluster_size) and a sensible default, gives every point a cluster‐membership *probability* and an outlier score (

```python
import pandas as pd
from hdbscan import HDBSCAN
from sklearn.preprocessing import StandardScaler

# df has features extracted from proxy logs
features = [
    "avg_interval",      # seconds between requests
    "uri_length_mean",   # average URI length
    "user_agent_entropy" # Shannon entropy of UA string
]
X = StandardScaler().fit_transform(df[features])

hdb = HDBSCAN(min_cluster_size=15,  # at least 15 similar beacons to be a group
              metric="euclidean",
              prediction_data=True)
labels = hdb.fit_predict(X)

df["cluster"] = labels
# Anything with label == -1 is noise → inspect as potential C2
suspects = df[df["cluster"] == -1]
print("Suspect beacon count:", len(suspects))
```

### exploitation: Modern Open-Source Tooling (2024-2025)

PyOD 2.x (released May 2024) added *ECOD*, *COPOD* and GPU-accelerated *AutoFormer* detectors. It now ships a benchmark sub-command that lets you compare 30+ algorithms on your dataset with one line of code: pyod benchmark --input logs.csv --label attack --n_jobs 8 Anomalib v1.5 (Feb 2025) focuses on vision but also contains a generic PatchCore implementation – handy for screenshot-based phishing page detection. scikit-learn 1.5 (Nov 2024) finally exposes score_samples for *HDBSCAN* via the new

```python
from pyod.models import ECOD, IForest
from pyod.utils.data import generate_data, evaluate_print
from pyod.utils.example import visualize

X_train, y_train, X_test, y_test = generate_data(
    n_train=5000, n_test=1000, n_features=16,
    contamination=0.02, random_state=42)

models = [ECOD(), IForest()]

# majority vote – flag if any model thinks it is anomalous
anomaly_scores = sum(m.fit(X_train).decision_function(X_test) for m in models) / len(models)

evaluate_print("Ensemble", y_test, anomaly_scores)
```

## Source

- Repository: `HackTricks-wiki/hacktricks`
- Path: `src/AI/AI-Unsupervised-Learning-Algorithms.md`
- Commit: `fa80fac5c88b43a9f461fcf47f4fe5962178e48e`
- URL: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-Unsupervised-Learning-Algorithms.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
