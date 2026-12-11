# File: src/common.py (dipakai SEMUA notebook, jangan diubah sendiri-sendiri)
# Dibuat oleh Aldi (T2-B). Perubahan hanya lewat pull request dan kesepakatan kelompok.
import pandas as pd
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import make_scorer, recall_score, precision_score, f1_score

RANDOM_STATE = 42  # usulan; ditetapkan sekali, tidak diubah untuk mencari hasil bagus
TARGET = "label"  # 0 = Phishing (kelas positif), 1 = Legitimate
TRAIN_PATH = "data/processed/train.csv"
TEST_PATH = "data/processed/test.csv"

CV = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
SCORING = {
    "recall_phishing": make_scorer(recall_score, pos_label=0),
    "precision_phishing": make_scorer(precision_score, pos_label=0),
    "f1_phishing": make_scorer(f1_score, pos_label=0),
}


def load_split():
    """Baca data latih dan uji yang sama untuk semua anggota (kolom numerik saja)."""
    train = pd.read_csv(TRAIN_PATH, index_col=0)
    test = pd.read_csv(TEST_PATH, index_col=0)
    y_train, y_test = train[TARGET], test[TARGET]
    X_train = train.drop(columns=TARGET).select_dtypes(include="number")
    X_test = test[X_train.columns]
    return X_train, X_test, y_train, y_test
