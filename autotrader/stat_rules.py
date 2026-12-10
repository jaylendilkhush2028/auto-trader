"""Statistical, machine-learning and reinforcement-learning rules (categories 301-340 of Jaylen's list).

All models are fitted walk-forward: a model used on bar t was fitted only on rows whose labels were known by
bar t (a label is the NEXT bar's return, so the newest usable row is t-1). Nothing is fitted on the full
history. Families are daily-only (they are not exposed as intraday rules).

- ou_reversion: Ornstein-Uhlenbeck mean reversion with a rolling AR(1) fit and half-life filter.
- kalman_trend / kalman_pairs: local-linear-trend filter; dynamic hedge-ratio pairs (Chan 2013).
- markov_chain / bayes_updown: transition probabilities of up/down-day states; Beta posterior of the up-day rate.
- hmm_regime: 2-state Gaussian hidden Markov model (Baum-Welch, refitted every `refit` bars on past data),
  long while the filtered probability of the high-mean state is above 50% (Hamilton 1989 regime switching).
- q_learning: tabular Q-learning over 8 market states (trend, 5-day move, volatility regime).
- wf_model: walk-forward classifiers from scikit-learn (logistic, ridge/lasso/elastic-net logistic, LDA, QDA,
  naive Bayes, KNN, SVM, random forest, gradient boosting, MLP neural net, polynomial logistic, linear
  regression, soft-voting ensemble) on 12 price/volume features. XGBoost / LightGBM / CatBoost are gradient-
  boosted trees: HistGradientBoosting (LightGBM's algorithm) stands in so no extra packages are needed.
Names must not use the ml_ prefix (the ML generator owns it).
"""
from __future__ import annotations

import math
import os

import numpy as np
import pandas as pd

from .families import _sma, family
from .indicators import rsi
from .price_action import NAN, _sim

FAST = os.environ.get("AUTOTRADER_ML_FAST") == "1"


def _per_col(d, fn):
    out = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    for s in d.close.columns:
        out[s] = fn(s)
    return out.fillna(0.0) / max(out.shape[1], 1)


@family
def ou_reversion(d, n=60, entry=1.5, exit=0.5, max_hl=30, short=False):
    """Ornstein-Uhlenbeck: fit x_t = a + b x_{t-1} on the last n log prices; when 0 < b < 1 and the half-life
    -ln2/ln b is at most max_hl bars, s = (x - a/(1-b)) / equilibrium sd. Buy s < -entry, exit s > -exit."""
    x = np.log(d.close)
    xl = x.shift(1)
    cov = x.rolling(n).cov(xl)
    var = xl.rolling(n).var()
    b = cov / var
    a = x.rolling(n).mean() - b * xl.rolling(n).mean()
    resid_var = (x.rolling(n).var() - b * cov).clip(lower=1e-12)
    ok = (b > 0) & (b < 1)
    mu = a / (1 - b)
    sig = np.sqrt(resid_var / (1 - b ** 2).clip(lower=1e-6))
    hl = -math.log(2) / np.log(b.where(ok))
    sc = ((x - mu) / sig).where(ok & (hl <= max_hl))

    def one(s):
        v = sc[s].values
        z = np.full(len(v), NAN)
        return _sim(d.close[s].values, np.nan_to_num(v, nan=0) < -entry, z, z,
                    (np.nan_to_num(v, nan=0) > entry) if short else None, z, z, 0,
                    exit_l=~(v < -exit), exit_s=~(v > exit))
    return _per_col(d, one)


@family
def kalman_trend(d, q=1e-5, r=1e-3, thr=0.0, short=False):
    """Local linear trend Kalman filter on log price (level + slope, process noise q, observation noise r).
    Long while the filtered slope is above thr (per bar), short below -thr if short=True."""
    def one(s):
        y = np.log(d.close[s].values)
        n = len(y)
        out = np.zeros(n)
        xk = np.array([y[0] if not np.isnan(y[0]) else 0.0, 0.0])
        P = np.eye(2)
        F = np.array([[1.0, 1.0], [0.0, 1.0]])
        Q = np.array([[q, 0], [0, q]])
        H = np.array([1.0, 0.0])
        started = False
        for i in range(n):
            if np.isnan(y[i]):
                continue
            if not started:
                xk, started = np.array([y[i], 0.0]), True
                continue
            xk = F @ xk
            P = F @ P @ F.T + Q
            S = H @ P @ H + r
            K = P @ H / S
            xk = xk + K * (y[i] - H @ xk)
            P = P - np.outer(K, H) @ P
            out[i] = 1.0 if xk[1] > thr else (-1.0 if short and xk[1] < -thr else 0.0)
        out[:60] = 0
        return out
    return _per_col(d, one)


@family
def kalman_pairs(d, a="XLK", b="QQQ", delta=1e-4, ve=1e-3, entry=1.0, exit=0.0):
    """Kalman-filter pairs trading (Chan, 'Algorithmic Trading' 2013): the hedge ratio and intercept follow a
    random walk; z = forecast error / its standard deviation. Buy the spread (long a, short beta x b) when
    z < -entry, sell it when z > entry, close when z crosses `exit`."""
    out = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    if a not in d.close.columns or b not in d.close.columns:
        return out
    ya, xb = d.close[a].values, d.close[b].values
    n = len(ya)
    th = np.zeros(2)
    P = np.zeros((2, 2))
    Vw = delta / (1 - delta) * np.eye(2)
    R = None
    zs, beta = np.full(n, NAN), np.full(n, NAN)
    for i in range(n):
        if np.isnan(ya[i]) or np.isnan(xb[i]):
            continue
        F = np.array([xb[i], 1.0])
        R = P + Vw if R is not None else np.zeros((2, 2))
        yhat = F @ th
        Qv = F @ R @ F + ve
        e = ya[i] - yhat
        zs[i] = e / np.sqrt(Qv)
        beta[i] = th[0]                      # hedge ratio known BEFORE this bar's update
        K = R @ F / Qv
        th = th + K * e
        P = R - np.outer(K, F) @ R
    zs[:60] = NAN
    z = np.full(n, NAN)
    v = np.nan_to_num(zs)
    pos = _sim(ya, v < -entry, z, z, v > entry, z, z, 0, exit_l=v > -exit if exit else v > 0,
               exit_s=v < exit if exit else v < 0)
    bb = np.clip(np.nan_to_num(beta, nan=1.0), 0.2, 5)
    out[a] = pos / (1 + bb)
    out[b] = -pos * bb / (1 + bb)
    return out


@family
def markov_chain(d, k=2, window=500, thr=0.55, short=False):
    """Markov chain of up/down days: the state is the pattern of the last k days' directions (2^k states).
    P(next day up | state) is estimated from the last `window` days' transitions; long when it exceeds thr."""
    r = d.close.pct_change()
    up = (r > 0).astype(float)
    k = max(1, int(k))

    def one(s):
        u = up[s].values
        n = len(u)
        st = np.zeros(n, int)
        for j in range(k):
            st += (np.r_[np.zeros(j), u[:n - j]] > 0).astype(int) << j
        out = np.zeros(n)
        prev_state = np.r_[-1, st[:-1]]
        for sv in range(2 ** k):
            hit = pd.Series(np.where(prev_state == sv, u, np.nan))
            p = hit.rolling(window, min_periods=max(20, window // (3 * 2 ** k))).mean().ffill().values
            mask = st == sv
            out[mask & (p > thr)] = 1.0
            if short:
                out[mask & (p < 1 - thr)] = -1.0
        out[: k + 30] = 0
        return out
    return _per_col(d, one)


@family
def bayes_updown(d, window=60, prior=10, conf=0.8, short=False):
    """Bayesian up-day rate: Beta(prior/2 + ups, prior/2 + downs) over the last `window` days. Long when the
    posterior probability that the up-day rate exceeds 50% is above `conf` (normal approximation)."""
    r = d.close.pct_change()
    ups = (r > 0).astype(float).rolling(window).sum()
    dns = (r < 0).astype(float).rolling(window).sum()
    al, be = prior / 2 + ups, prior / 2 + dns
    m = al / (al + be)
    sd = np.sqrt(al * be / ((al + be) ** 2 * (al + be + 1)))
    zsc = (m - 0.5) / sd
    p = 0.5 * (1 + np.vectorize(math.erf)(zsc.fillna(0).values / math.sqrt(2)))
    p = pd.DataFrame(p, index=r.index, columns=r.columns)
    w = (p > conf).astype(float) - ((p < 1 - conf).astype(float) if short else 0.0)
    w.iloc[:window] = 0.0
    return w / max(w.shape[1], 1)


def _hmm_fit(x, iters=20):
    """Baum-Welch for a 2-state Gaussian HMM on returns x (scaled forward-backward)."""
    n = len(x)
    mu = np.array([np.percentile(x, 25), np.percentile(x, 75)])
    sd = np.array([x.std() * 1.5, x.std() * 0.7]) + 1e-9
    A = np.array([[0.95, 0.05], [0.05, 0.95]])
    pi = np.array([0.5, 0.5])
    for _ in range(iters):
        B = np.exp(-0.5 * ((x[:, None] - mu) / sd) ** 2) / (sd * np.sqrt(2 * np.pi)) + 1e-300
        al = np.zeros((n, 2))
        c = np.zeros(n)
        al[0] = pi * B[0]
        c[0] = al[0].sum()
        al[0] /= c[0]
        for t in range(1, n):
            al[t] = (al[t - 1] @ A) * B[t]
            c[t] = al[t].sum()
            al[t] /= c[t]
        be = np.ones((n, 2))
        for t in range(n - 2, -1, -1):
            be[t] = (A @ (B[t + 1] * be[t + 1])) / c[t + 1]
        g = al * be
        g /= g.sum(1, keepdims=True)
        xi = (al[:-1, :, None] * A[None] * (B[1:] * be[1:])[:, None, :]) / c[1:, None, None]
        A = xi.sum(0) / g[:-1].sum(0)[:, None]
        A /= A.sum(1, keepdims=True)
        pi = g[0]
        w = g.sum(0)
        mu = (g * x[:, None]).sum(0) / w
        sd = np.sqrt((g * (x[:, None] - mu) ** 2).sum(0) / w) + 1e-9
    return mu, sd, A


@family
def hmm_regime(d, refit=63, train=1000, min_train=500, iters=20, thr=0.5):
    """Two-state Gaussian hidden Markov model of daily returns (Hamilton 1989; Ang & Bekaert 2002), refitted
    every `refit` days on the past `train` days only. Between refits the filtered (not smoothed) probability of
    the higher-mean state is updated bar by bar; long while it is above thr."""
    if FAST:
        refit, iters = max(refit, 252), min(iters, 5)
    r = d.close.pct_change()

    def one(s):
        x = r[s].values
        n = len(x)
        out = np.zeros(n)
        params = None
        p = np.array([0.5, 0.5])
        for t in range(1, n):
            if np.isnan(x[t]):
                continue
            if t >= min_train and (params is None or (t - min_train) % refit == 0):
                hist = x[max(1, t - train):t + 1]
                hist = hist[~np.isnan(hist)]
                if len(hist) >= min_train // 2:
                    params = _hmm_fit(hist, iters)
                    p = np.array([0.5, 0.5])
            if params is None:
                continue
            mu, sd, A = params
            b = np.exp(-0.5 * ((x[t] - mu) / sd) ** 2) / sd + 1e-300
            p = (p @ A) * b
            p /= p.sum()
            out[t] = 1.0 if p[int(np.argmax(mu))] > thr else 0.0
        return out
    return _per_col(d, one)


@family
def q_learning(d, alpha=0.05, gamma=0.9, margin=0.0, cost=0.0005):
    """Tabular Q-learning (Watkins 1989) with 8 states: above/below the 50-day average, 5-day move up/down,
    20-day volatility above/below its 1-year median. Actions: flat or long. Both actions' outcomes are known
    each day (flat earns 0, long earns the day's return minus a switching cost), so both Q-values are updated
    online from past data only; the policy is long when Q(long) > Q(flat) + margin."""
    c = d.close
    r = c.pct_change()
    s1 = (c > _sma(c, 50)).astype(int)
    s2 = (c > c.shift(5)).astype(int)
    vol = r.rolling(20).std()
    s3 = (vol > vol.rolling(252, min_periods=126).median()).astype(int)
    state = s1 * 4 + s2 * 2 + s3

    def one(s):
        st, ret = state[s].values, r[s].fillna(0).values
        n = len(st)
        Q = np.zeros((8, 2))
        Q[:, 1] = 1e-4                     # mild optimism so long is tried
        out = np.zeros(n)
        a_prev = 0
        for t in range(1, n):
            sp, sc_ = st[t - 1], st[t]
            fut = gamma * Q[sc_].max()
            Q[sp, 1] += alpha * (ret[t] - cost * (a_prev == 0) + fut - Q[sp, 1])
            Q[sp, 0] += alpha * (0.0 - cost * (a_prev == 1) + fut - Q[sp, 0])
            a = 1 if Q[sc_, 1] > Q[sc_, 0] + margin else 0
            out[t] = a
            a_prev = a
        out[:252] = 0
        return out
    return _per_col(d, one)


# ---------------------------------------------------------------- walk-forward scikit-learn models
def features(d, s) -> pd.DataFrame:
    c, h, l, v = d.close[s], d.high[s], d.low[s], d.volume[s]
    r = c.pct_change()
    f = pd.DataFrame({
        "r1": r, "r5": c.pct_change(5), "r21": c.pct_change(21), "r63": c.pct_change(63), "r126": c.pct_change(126),
        "vol21": r.rolling(21).std(), "volratio": r.rolling(21).std() / r.rolling(126).std(),
        "rsi14": rsi(c.to_frame(), 14)[s] / 100, "d50": c / _sma(c, 50) - 1, "d200": c / _sma(c, 200) - 1,
        "vz": (v - v.rolling(20).mean()) / v.rolling(20).std(), "ibs": (c - l) / (h - l).replace(0, np.nan),
    })
    return f.replace([np.inf, -np.inf], np.nan)


def _logit_l1(LogisticRegression, l1_ratio: float, **kw):
    """L1 / elastic-net logistic regression on any scikit-learn: 1.8+ drops `penalty` (l1_ratio alone picks it),
    older versions need penalty="l1" / "elasticnet" (the "lasso" and "elastic_net" models of the walk-forward rules)."""
    import inspect
    if "penalty" not in inspect.signature(LogisticRegression).parameters:
        return LogisticRegression(l1_ratio=l1_ratio, **kw)
    if l1_ratio >= 1.0:
        return LogisticRegression(penalty="l1", **kw)
    return LogisticRegression(penalty="elasticnet", l1_ratio=l1_ratio, **kw)


def _make_model(name):
    from sklearn.discriminant_analysis import LinearDiscriminantAnalysis, QuadraticDiscriminantAnalysis
    from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier, VotingClassifier
    from sklearn.linear_model import LinearRegression, LogisticRegression
    from sklearn.naive_bayes import GaussianNB
    from sklearn.neighbors import KNeighborsClassifier
    from sklearn.neural_network import MLPClassifier
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import PolynomialFeatures, StandardScaler
    from sklearn.svm import SVC
    small = FAST
    m = {
        "logistic": lambda: LogisticRegression(C=1.0, max_iter=500),
        "ridge": lambda: LogisticRegression(C=0.1, max_iter=500),
        "lasso": lambda: _logit_l1(LogisticRegression, 1.0, C=0.1, solver="liblinear"),
        "elastic_net": lambda: _logit_l1(LogisticRegression, 0.5, C=0.1, solver="saga", max_iter=2000),
        "lda": lambda: LinearDiscriminantAnalysis(),
        "qda": lambda: QuadraticDiscriminantAnalysis(reg_param=0.1),
        "naive_bayes": lambda: GaussianNB(),
        "knn": lambda: KNeighborsClassifier(n_neighbors=50),
        "svm": lambda: SVC(C=1.0, kernel="rbf", probability=False),
        "random_forest": lambda: RandomForestClassifier(n_estimators=20 if small else 100, max_depth=4,
                                                        min_samples_leaf=20, random_state=0, n_jobs=1),
        "gbm": lambda: HistGradientBoostingClassifier(max_iter=20 if small else 100, max_depth=3, learning_rate=0.05,
                                                      random_state=0),
        "mlp": lambda: MLPClassifier(hidden_layer_sizes=(16,), alpha=1e-3, max_iter=50 if small else 300,
                                     random_state=0),
        "poly_logistic": lambda: make_pipeline(PolynomialFeatures(2), LogisticRegression(C=0.05, max_iter=1000)),
        "linreg": lambda: LinearRegression(),
    }
    if name == "ensemble":
        return make_pipeline(StandardScaler(), VotingClassifier(
            [("lr", m["logistic"]()), ("rf", m["random_forest"]()), ("gb", m["gbm"]())], voting="soft"))
    if name not in m:
        raise ValueError(name)
    est = m[name]()
    return est if name in ("random_forest", "gbm") else make_pipeline(StandardScaler(), est)


@family
def wf_model(d, model="logistic", refit=126, train=1000, min_train=500, thr=0.55, short=False):
    """Walk-forward machine-learning timing: every `refit` days a classifier is trained on the past `train`
    days (features at day j, label = whether day j+1 was up; only labels already known are used) and then
    predicts the next `refit` days. Long when the predicted probability of an up day is above thr (for
    linreg/svm: a positive predicted return / decision value). Twelve features: 1/5/21/63/126-day returns,
    21-day volatility and its ratio to 126-day, RSI(14), distance to the 50/200-day averages, volume z-score, IBS."""
    if FAST:
        refit, train = max(refit, 504), min(train, 500)

    def one(s):
        f = features(d, s)
        ret = d.close[s].pct_change().values
        ret_next = np.r_[ret[1:], np.nan]          # label of row j = day j+1's return (used only for j <= t-1)
        X = f.values
        n = len(X)
        out = np.zeros(n)
        good = ~np.isnan(X).any(1)
        t = min_train
        while t < n:
            lo = max(0, t - train)
            rows = np.arange(lo, t)                 # rows j <= t-1: label (day j+1 <= t) is known at t
            rows = rows[good[rows]]
            if len(rows) >= min_train // 2:
                est = _make_model(model)
                yy = ret_next[rows] if model == "linreg" else (ret_next[rows] > 0).astype(float)
                if model != "linreg" and len(np.unique(yy)) < 2:
                    t += refit
                    continue
                import warnings
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    est.fit(X[rows], yy)
                pred_rows = np.arange(t, min(n, t + refit))
                pr = pred_rows[good[pred_rows]]
                if len(pr):
                    if model == "linreg":
                        sc = est.predict(X[pr])
                        out[pr] = np.where(sc > 0, 1.0, -1.0 if short else 0.0)
                    elif model == "svm":
                        sc = est.decision_function(X[pr])
                        out[pr] = np.where(sc > 0, 1.0, -1.0 if short else 0.0)
                    else:
                        p = est.predict_proba(X[pr])[:, 1]
                        out[pr] = np.where(p > thr, 1.0, np.where((p < 1 - thr) & short, -1.0, 0.0))
            t += refit
        return out
    return _per_col(d, one)


ML_MODELS = ("logistic", "ridge", "lasso", "elastic_net", "lda", "qda", "naive_bayes", "knn", "svm", "random_forest",
             "gbm", "mlp", "poly_logistic", "linreg", "ensemble")
