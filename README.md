# Smart Fraud Shield AI

**Detectarea tranzacțiilor bancare suspecte prin metode de algebră liniară și inteligență artificială**

* **Disciplina:** Matematică (Anul I)
* **Student:** Gheorghe Mihai (Grupa 1035)
* **Profesor coordonator:** Covei Dragoș Pătru

---

## Descrierea proiectului

Acest depozit conține implementarea în Python a modelului matematic propus pentru analiza comportamentului de cumpărare al unui client și detectarea automată a tranzacțiilor bancare suspecte (anomalii) în sectorul *FinTech*.

## Metode matematice utilizate

* **Algebră liniară:** reprezentare vectorială și matricială a tranzacțiilor ($A \in \mathbb{R}^{m \times 3}$), produs scalar, norma euclidiană ($\|t - \mu\|_2$) și similaritatea cosinus ($S(t, \mu) = \frac{t \cdot \mu}{\|t\|_2 \cdot \|\mu\|_2}$).
* **Statistică și modelare:** calcularea profilului obișnuit al clientului prin vectorul mediu (centroidul $\mu$) și stabilirea dinamică a pragului de alertă pe baza distanțelor istorice.
* **Inteligență artificială:** învățare nesupervizată (*Anomaly Detection*), cu posibilitate de extindere la scară largă prin **PCA** și descompunerea **SVD** ($A = U \Sigma V^T$).

## Cum se rulează codul

1. Instalează biblioteca necesară:
```bash
pip install -r requirements.txt
