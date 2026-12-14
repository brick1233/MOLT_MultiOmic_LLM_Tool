---
name: mogat_implementation
description: MOGAT code + hyperparameters - PyTorch/PyG GATConv, paper grid vs repo settings; VERIFIED repo findings - heads=1, edge weights ignored, test set drives early stopping + embedding selection (leakage)
metadata:
  type: stat-fact
---

## Paper-stated
- Python 3.9.13, PyTorch 1.12.1, CUDA 11.6; 8x NVIDIA A100 40GB.
- 2 GAT layers per omic graph; LeakyReLU slope 0.2.
- Grid search (Table 5): GAT hidden dim [128,256,512,1024]; GAT lr [0.01,0.001,0.0001]; GAT epochs [100,200,500]; GAT heads [1,2,4,8]; MLP lr [0.1,0.01,0.001,0.0001,0.00001]; MLP hidden [(32),(64),(128),(256),(512),(32,32),(64,32),(128,32),(256,32)]; MLP epochs [200,500,1000,1500]. Chosen values bolded in table — not recoverable from text, except embedding size 512 (from 8 x 512).
- MLP tuned by randomized grid search, separately per omic combination (255 sets).
- Metrics: accuracy, weighted-F1, macro-F1; 10 runs, mean ± SD.
- Train/test split procedure NOT described in paper text.

## Repo — github.com/MezbahJUCSE39/MOGAT (HEAD a861dac34d42; verified 2026-12-10)
Files: `mogat1.py` (train per-omic GAT, save embeddings), `mogat2.py` (combine embeddings, classifier over all omic subsets), `lib/module2.py` (Net with PyG `GATConv`), `data/sample_data/`, `Requirements.txt`, `environment.yml`. Needs precomputed `edges_<network>.pkl`. No LICENSE file seen. Supplementary (feature lists, CNA processing, WGCNA modules): https://www.mdpi.com/article/10.3390/ijms25052788/s1 — not read.
Requirements: pytorch 1.13.0, torch-geometric 2.1.0.post1, scikit-learn 1.0.2, python 3.7, xgboost 1.6.2 (differ from paper's versions).

Verified repo findings (repo code, distinct from paper claims):
- Single attention head, contradicting paper's multi-head claim: `lib/module2.py` L11 `self.conv1 = GATConv(in_size, hid_size, heads=1, concat=False)`; L12 `self.conv2 = GATConv(hid_size, out_size, heads=1, concat=False)`. Forward: L16 `x_emb = self.conv1(x, edge_index, edge_weight)` → `F.relu` → L19 `F.dropout(x, training=self.training)` (p default 0.5) → conv2; L23 `return x, x_emb`. Embedding = conv1 output (pre-ReLU).
- Edge weights ignored: module2.py L15 passes `data.edge_attr` (mogat1.py L201 builds it from edge-list column 3) as 3rd positional arg (= `edge_attr`), but `edge_dim` unset → PyG `lin_edge = None` (gat_conv.py L175-180) → `if edge_attr is not None and self.lin_edge is not None` (L395) false → attention never uses weights; graph effectively unweighted.
- TEST-SET LEAKAGE (confirmed): tuning phase validates on inner fold of `train_valid_idx` (L205-215) — clean. Final per-omic fit uses test set as validation mask: L258 `train_mask = ... train_valid_idx`; L260 `valid_mask = np.array([i in set(test_idx) for i in range(data.x.shape[0])])`; L261 `data.valid_mask = torch.tensor(valid_mask, device=device)`; validate() L105-107 computes loss on `data.valid_mask`. Test loss drives early stopping (L286 `if epoch >= min_epochs and patience_count >= patience: break`) and picks saved embedding (L279-282 `if this_valid_loss < min_valid_loss: ... selected_emb = emb`; L292 `pickle.dump(selected_emb, f)`). Saved `Emb_<net>.pkl` thus selected on test labels, then fed to MLP evaluated on same `test_idx` → optimistic reported metrics. Plus transductive graph: test nodes in graph during training (labels masked) → test features enter message passing.
- `mogat1.py` settings: Adam, CrossEntropyLoss; split 80/20 `train_test_split(stratify=labels, random_state=404)` or precomputed `mask_values.pkl`; tuning on first fold of `RepeatedStratifiedKFold(n_splits=4, n_repeats=1)`; lr grid [0.01,0.001,0.0001], `hid_sizes=[512]`; max_epochs 500, min_epochs 200, patience 30; `xtimes2 = 10` repeats, median of min val loss (L19-26, L126-131, L193-249).
- `mogat2.py`: concatenates embeddings AND raw features (`torch.cat((emb, allx), dim=1)`, L202) — paper says embeddings only → gain not purely attributable to GAT. sklearn `MLPClassifier(solver='adam', activation='relu', early_stopping=True)`; `RandomizedSearchCV(scoring='f1_macro', cv=4, n_iter=xtimes)` with xtimes=50; default grid hidden (64,32), lr 0.001, max_iter 1500, n_iter_no_change 100. Refit `xtimes2 = 10` times on SAME split → SD reflects MLP init only, not split variability.
- Code structure (mask_values.pkl, xtimes2, feature_networks_integration, module naming) closely mirrors SUPREME repo (observation (repo); [[supreme_framework]]).

## Steps to reproduce on own data (fixing above)
Build X (concat selected z-scored features; selection inside training folds) → per-omic kNN(k=3) edge list → PyG `Data(x, edge_index, y)` with train/val/test masks → 2-layer `GATConv` per graph (set `edge_dim=1` if similarity weights should matter; set heads explicitly) → early stopping + embedding selection on a validation split carved from TRAINING nodes only → extract hidden embeddings → concat → classifier → evaluate once on test; repeat over multiple splits, report SD over splits.

**Source:** Tanvir2024-oq p.14-15, Table 5; repo github.com/MezbahJUCSE39/MOGAT mogat1.py, mogat2.py, lib/module2.py (repo, verified 2026-12-10); PyG torch_geometric/nn/conv/gat_conv.py (pkg source, verified 2026-12-10)
