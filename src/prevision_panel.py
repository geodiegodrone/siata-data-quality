"""Exportación horaria de la evaluación externa de B."""
from pathlib import Path

OUT = Path("parte2/panel")
METODOS = {"t": "Lineal", "nivel": "Base", "radiacion": "Bosque", "p1": "Bosque"}


def guardar(pron):
    for variable, modelo in METODOS.items():
        f = pron.loc[(pron.variable == variable) & (pron.modelo == modelo),
                     ["inf", "pred", "sup"]].copy()
        assert f.index.is_unique and len(f)
        assert (f.inf <= f.pred).all() and (f.pred <= f.sup).all()
        f.index = f.index.strftime("%Y-%m-%dT%H")
        f.to_json(OUT / (variable + ".json"), orient="index", double_precision=5)
