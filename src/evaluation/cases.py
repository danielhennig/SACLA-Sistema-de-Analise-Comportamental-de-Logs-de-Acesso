"""Casos de alerta para a apresentação (D57): análise descritiva de saídas já gravadas.

Escolhe, por uma regra fixa, exemplos concretos da semana de teste da simulação de referência,
com o detector do relatório (primeira semente de avaliação):

- por tipo de anomalia, o episódio de maior escore que contém um cenário do tipo;
- o alarme falso de maior escore (episódio sem cenário do manifesto);
- o cenário não detectado de maior intensidade (empate: o que começa primeiro).

Junto vai o placar de cada tipo (semente do relatório, média das sementes, regras e combinação),
para que o caso mais evidente não passe por típico. Nada é treinado nem ajustado: as entradas são
o relatório, os escores do teste, os limiares por semente e o manifesto versionado, que é a única
fonte de rótulos.
"""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Any, cast

import numpy as np
import pandas as pd

from evaluation.confirmatory import scenario_rates
from evaluation.experiment import ID_COLUMNS
from evaluation.metrics import scenario_detection
from evaluation.plots import INTENSITIES, TYPE_LABELS
from sacla.config import ConfigError
from sacla.report import display_time, local_stamp

log = logging.getLogger(__name__)

Array = np.ndarray[Any, Any]

DETECTED, FALSE_ALARM, MISSED = "detectado", "alarme falso", "não detectado"
# Nomes do manifesto (config/profiles.yaml e config/anomalies.yaml) para o texto em português;
# o que não estiver aqui aparece como está.
ROLE_LABELS = {"servico_app": "serviço web", "servico_batch": "serviço batch"}
NETWORK_LABELS = {"lan": "rede local", "app": "rede de aplicação", "externa": "rede externa"}
PARAM_LABELS = {
    "action": "ação",
    "rows": "linhas",
    "attempts": "tentativas",
    "target_statements": "comandos previstos",
    "actions": "ações",
    "actions_requested": "ações pedidas",
    "actions_per_hour": "ações por hora",
    "rate_multiplier": "multiplicador da taxa normal",
    "pages": "páginas",
    "page_size": "linhas por página",
}
DETECTORS = ("isolation_forest", "regras", "if_mais_regras")
CASE_COLUMNS = [
    "caso",
    "tipo",
    "intensidade",
    "inedito",
    "usuario",
    "papel",
    "rede",
    "cenario",
    "injetado",
    "cenario_inicio",
    "cenario_fim",
    "episodio",
    "episodio_inicio",
    "episodio_fim",
    "janelas",
    "escore",
    "posicao",
    "explicacao",
    *DETECTORS,
]


@dataclass
class CaseInputs:
    """Saídas já gravadas da avaliação que os casos usam."""

    run_id: str
    seed: int  # semente do relatório
    threshold: float  # limiar do relatório (o da semente acima, escolhido na validação)
    flagged_windows: int  # janelas sinalizadas no relatório
    episodes: pd.DataFrame  # episodios.csv + tem_cenario, tipos e cenarios do anexo
    scores: pd.DataFrame  # test_scores.parquet: escores por semente, regras e cenários
    seeds: list[int]
    thresholds: list[float]  # limiar de cada semente, na ordem de `seeds`
    manifest: pd.DataFrame  # cenários do período de teste


def load_inputs(exp_dir: Path, simulation_results: Path, seeds: list[int]) -> CaseInputs:
    """Lê o relatório, os escores e limiares do teste e o manifesto versionado da simulação."""
    metrics = json.loads((exp_dir / "metrics.json").read_text(encoding="utf-8"))
    run_id = str(metrics["run_id"])
    report = exp_dir / "relatorio"
    summary = json.loads((report / "resumo_anexo.json").read_text(encoding="utf-8"))
    seed = int(summary["semente"])
    if seed not in seeds:
        raise ConfigError(f"semente do relatório ({seed}) fora de evaluation_seeds {seeds}")
    annex = pd.read_csv(
        report / "anexo_episodios_vs_manifesto.csv",
        dtype={"tipos": str, "cenarios": str},
        keep_default_na=False,
    )
    episodes = pd.read_csv(report / "episodios.csv", keep_default_na=False).merge(
        annex[["episodio", "tem_cenario", "tipos", "cenarios"]],
        on="episodio",
        validate="one_to_one",
    )
    episodes["tem_cenario"] = episodes["tem_cenario"].astype(bool)
    by_seed = pd.read_csv(exp_dir / "tables" / "test_seeds.csv").set_index("seed")["threshold"]
    thresholds = [float(by_seed[s]) for s in seeds]
    manifest = pd.read_csv(simulation_results / run_id / "manifest.csv")
    return CaseInputs(
        run_id=run_id,
        seed=seed,
        threshold=thresholds[seeds.index(seed)],
        flagged_windows=int(summary["janelas_sinalizadas"]),
        episodes=episodes,
        scores=pd.read_parquet(exp_dir / "scores" / "test_scores.parquet"),
        seeds=seeds,
        thresholds=thresholds,
        manifest=manifest[manifest["split"] == "test"].reset_index(drop=True),
    )


def seed_flags(scores: pd.DataFrame, seeds: list[int], thresholds: list[float]) -> dict[str, Array]:
    """Sinalizações no teste: (janelas, sementes); as regras têm uma coluna (run_flags)."""
    tuned = np.column_stack(
        [scores[f"score_seed{s}"].to_numpy() >= t for s, t in zip(seeds, thresholds, strict=True)]
    )
    rules = scores["regra_any"].to_numpy().astype(bool)[:, None]
    return {"isolation_forest": tuned, "regras": rules, "if_mais_regras": tuned | rules}


def report_scenarios(episodes: pd.DataFrame) -> set[int]:
    """Cenários que aparecem em algum episódio do relatório (detectados pela semente dele)."""
    return {int(i) for ids in episodes["cenarios"] for i in str(ids).split("|") if i}


def check_report(inputs: CaseInputs, flags: dict[str, Array]) -> None:
    """Os escores gravados têm de reproduzir o relatório: mesmas janelas e mesmos cenários."""
    column = flags["isolation_forest"][:, inputs.seeds.index(inputs.seed)]
    if int(column.sum()) != inputs.flagged_windows:
        raise ConfigError(
            f"escores da semente {inputs.seed} sinalizam {int(column.sum())} janelas; "
            f"o relatório tem {inputs.flagged_windows} (rode `tasks.py report`)"
        )
    detection = scenario_detection(inputs.scores[ID_COLUMNS], column, inputs.manifest)
    from_scores = set(detection.loc[detection["detected"], "scenario_id"].astype(int))
    if from_scores != report_scenarios(inputs.episodes):
        raise ConfigError("cenários detectados pelos escores diferem dos episódios do relatório")


def scoreboard(rates: pd.DataFrame, detected: set[int]) -> pd.DataFrame:
    """Por tipo e intensidade: cenários, detectados pela semente do relatório e médias."""
    table = rates.assign(semente_relatorio=rates["scenario_id"].isin(detected))
    return (
        table.groupby(["type", "intensity"])
        .agg(
            cenarios=("scenario_id", "size"),
            semente_relatorio=("semente_relatorio", "sum"),
            **{d: (d, "mean") for d in DETECTORS},
        )
        .reset_index()
    )


def type_order(manifest: pd.DataFrame) -> list[str]:
    """Tipos conhecidos pelo nome em português; o inédito por último."""
    novel = set(manifest.loc[manifest["novel"].astype(bool), "type"])
    return sorted(set(manifest["type"]), key=lambda t: (t in novel, TYPE_LABELS.get(t, t)))


def select_cases(
    inputs: CaseInputs, rates: pd.DataFrame, intensity_order: list[str], timezone: str
) -> pd.DataFrame:
    """Aplica a regra de seleção (D57) e devolve um caso por linha (CASE_COLUMNS)."""
    episodes, manifest = inputs.episodes, inputs.manifest
    by_score = ["score_max", "episodio"]
    rows: list[dict[str, Any]] = []
    for kind in type_order(manifest):
        of_type = episodes[episodes["tipos"].map(lambda t, k=kind: k in str(t).split("|"))]
        if of_type.empty:
            log.warning("nenhum episódio com cenário do tipo %s", kind)
            continue
        episode = of_type.sort_values(by_score, ascending=[False, True]).iloc[0]
        ids = {int(i) for i in str(episode["cenarios"]).split("|") if i}
        candidates = manifest[manifest["scenario_id"].isin(ids) & (manifest["type"] == kind)]
        scenario = candidates.sort_values("scenario_id").iloc[0]
        rows.append(_case(DETECTED, inputs, rates, timezone, scenario=scenario, episode=episode))

    false_alarms = episodes[~episodes["tem_cenario"]]
    if not false_alarms.empty:
        episode = false_alarms.sort_values(by_score, ascending=[False, True]).iloc[0]
        rows.append(_case(FALSE_ALARM, inputs, rates, timezone, episode=episode))

    # Só cenários com janelas no teste (os demais não têm escore para mostrar).
    missed = manifest[
        ~manifest["scenario_id"].isin(report_scenarios(episodes))
        & manifest["scenario_id"].isin(rates["scenario_id"])
    ]
    if not missed.empty:
        rank = {name: i for i, name in enumerate(intensity_order)}
        missed = missed.assign(_rank=missed["intensity"].map(rank).fillna(len(rank)))
        scenario = missed.sort_values(["_rank", "start_ms", "scenario_id"]).iloc[0]
        rows.append(_case(MISSED, inputs, rates, timezone, scenario=scenario))
    return pd.DataFrame(rows, columns=CASE_COLUMNS)


def _case(
    kind: str,
    inputs: CaseInputs,
    rates: pd.DataFrame,
    timezone: str,
    scenario: pd.Series | None = None,
    episode: pd.Series | None = None,
) -> dict[str, Any]:
    row: dict[str, Any] = dict.fromkeys(CASE_COLUMNS, "")
    row["caso"] = kind
    if scenario is not None:
        row.update(
            tipo=TYPE_LABELS.get(scenario["type"], scenario["type"]),
            intensidade=INTENSITIES.get(scenario["intensity"], scenario["intensity"]),
            inedito=bool(scenario["novel"]),
            usuario=scenario["user"],
            papel=ROLE_LABELS.get(scenario["role"], scenario["role"]),
            rede=NETWORK_LABELS.get(scenario["network"], scenario["network"]),
            cenario=int(scenario["scenario_id"]),
            injetado=_injected(scenario),
            cenario_inicio=display_time(local_stamp(int(scenario["start_ms"]), timezone)),
            cenario_fim=display_time(local_stamp(int(scenario["end_ms"]), timezone)),
        )
        rate = rates.loc[rates["scenario_id"] == scenario["scenario_id"]]
        for detector in DETECTORS:
            row[detector] = float(rate[detector].iloc[0]) if len(rate) else 0.0
    if episode is not None:
        row.update(
            usuario=episode["usuario"],
            episodio=int(episode["episodio"]),
            episodio_inicio=display_time(str(episode["inicio"])),
            episodio_fim=display_time(str(episode["fim"])),
            janelas=int(episode["janelas"]),
            escore=float(episode["score_max"]),
            posicao=int(episode["posicao"]),
            explicacao=str(episode["explicacao"]),
        )
    elif scenario is not None:
        # Sem episódio: o maior escore das janelas do cenário, na semente do relatório.
        column = f"score_seed{inputs.seed}"
        ids = inputs.scores["scenario_ids"].map(lambda v: str(v).split("|"))
        own = inputs.scores.loc[ids.map(lambda v: str(scenario["scenario_id"]) in v), column]
        best = float(own.max())
        row.update(
            janelas=len(own),
            escore=best,
            posicao=int((inputs.scores[column] > best).sum()) + 1,
        )
    return row


def _injected(scenario: pd.Series) -> str:
    """O que o manifesto diz que foi executado: parâmetros, comandos e falhas de login."""
    params = json.loads(scenario["params"]) if str(scenario["params"]).strip() else {}
    parts = [f"{PARAM_LABELS.get(key, key)}: {value}" for key, value in params.items()]
    if int(scenario["statements"]):
        parts.append(f"{int(scenario['statements'])} comando(s)")
    if int(scenario["failed_logins"]):
        parts.append(f"{int(scenario['failed_logins'])} falha(s) de login")
    return "; ".join(parts)


def run_cases(
    exp_dir: Path,
    simulation_results: Path,
    out_dir: Path,
    seeds: list[int],
    intensity_order: list[str],
    timezone: str,
    panel_source: str | None,
) -> Path:
    """Gera casos.csv, placar.csv e casos.md em `out_dir`; devolve o caminho do .md."""
    inputs = load_inputs(exp_dir, simulation_results, seeds)
    flags = seed_flags(inputs.scores, inputs.seeds, inputs.thresholds)
    check_report(inputs, flags)
    rates = scenario_rates(inputs.scores[ID_COLUMNS], flags, inputs.manifest)
    board = scoreboard(rates, report_scenarios(inputs.episodes))
    cases = select_cases(inputs, rates, intensity_order, timezone)
    out_dir.mkdir(parents=True, exist_ok=True)
    cases.to_csv(out_dir / "casos.csv", index=False, lineterminator="\n")
    board.to_csv(out_dir / "placar.csv", index=False, lineterminator="\n")
    path = out_dir / "casos.md"
    path.write_text(cases_markdown(inputs, cases, board, timezone, panel_source), encoding="utf-8")
    log.info("casos em %s", out_dir)
    return path


# --- Texto ------------------------------------------------------------------------------------


def cases_markdown(
    inputs: CaseInputs,
    cases: pd.DataFrame,
    board: pd.DataFrame,
    timezone: str,
    panel_source: str | None,
) -> str:
    scores, n_seeds = inputs.scores, len(inputs.seeds)
    start = display_time(local_stamp(int(scores["window_start_ms"].min()), timezone))
    end = display_time(local_stamp(int(scores["window_end_ms"].max()), timezone))
    lines = [
        "# Casos de alerta para a apresentação",
        "",
        f"Semana de teste da simulação de referência ({inputs.run_id}), de {start} a {end}. "
        f"Detector do relatório: semente {inputs.seed}, limiar {_num(inputs.threshold, 4)} "
        f"(escolhido na validação); {_int(len(scores))} janelas, "
        f"{_int(len(inputs.episodes))} episódios.",
        "",
        "> **Análise descritiva (D57).** Os casos saem de uma regra fixa, decidida antes de "
        "olhar os resultados e aplicada a saídas já gravadas; nada foi treinado nem ajustado. "
        "O caso de cada tipo é o mais evidente, não o típico: o placar mostra a taxa do tipo "
        "inteiro.",
        "",
        "**Regra de seleção.** Por tipo de anomalia, o episódio de maior escore que contém um "
        "cenário do tipo (empate: o menor número de episódio); o alarme falso de maior escore; e "
        "o cenário não detectado de maior intensidade (empate: o que começa primeiro).",
        "",
        "## Placar por tipo",
        "",
        f"| Tipo | Cenários | IF, semente {inputs.seed} | IF, média de {n_seeds} sementes "
        "| Regras | IF ∪ regras |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for kind in type_order(inputs.manifest):
        part = board[board["type"] == kind]
        total = int(part["cenarios"].sum())
        mean = {d: float((part[d] * part["cenarios"]).sum() / total) for d in DETECTORS}
        lines.append(
            f"| {TYPE_LABELS.get(kind, kind)} | {total} | "
            f"{int(part['semente_relatorio'].sum())} de {total} | "
            f"{_pct(mean['isolation_forest'])} | {_pct(mean['regras'])} | "
            f"{_pct(mean['if_mais_regras'])} |"
        )
    lines += [
        "",
        "Um cenário é detectado se ao menos uma das suas janelas é sinalizada. As colunas de "
        f"média são a fração de cenários detectados, na média das {n_seeds} sementes do modelo "
        "(as regras são determinísticas). Por tipo e intensidade: `placar.csv`.",
        "",
        "## Casos",
    ]
    records = cast(list[dict[str, Any]], cases.to_dict("records"))
    for number, case in enumerate(records, start=1):
        lines += ["", *_case_markdown(number, case, inputs, n_seeds, panel_source)]
    return "\n".join(lines) + "\n"


def _case_markdown(
    number: int, case: dict[str, Any], inputs: CaseInputs, n_seeds: int, panel: str | None
) -> list[str]:
    total = _int(len(inputs.scores))
    if case["caso"] == FALSE_ALARM:
        title = f"### {number}. Alarme falso ({case['usuario']})"
        what = "nenhum cenário do manifesto nessas janelas: é atividade normal do usuário."
    else:
        kind = str(case["tipo"])
        title = f"### {number}. {kind[:1].upper()}{kind[1:]} ({case['intensidade']}) — "
        title += case["caso"]
        what = (
            f"{case['usuario']} ({case['papel']}, {case['rede']}), "
            f"{_span(case['cenario_inicio'], case['cenario_fim'])}: {case['injetado']} "
            f"(cenário {case['cenario']})."
        )
    lines = [title, "", f"- **O que aconteceu:** {what}"]
    if case["caso"] == MISSED:
        lines.append(
            f"- **Por que não houve alerta:** o maior escore das {_windows(case['janelas'])} do "
            f"cenário foi {_num(case['escore'], 4)} ({case['posicao']}º maior entre {total}), "
            f"abaixo do limiar {_num(inputs.threshold, 4)}."
        )
    else:
        lines += [
            f"- **Alerta:** episódio {case['episodio']}, "
            f"{_span(case['episodio_inicio'], case['episodio_fim'])} "
            f"({_windows(case['janelas'])}); escore {_num(case['escore'], 4)}, "
            f"{case['posicao']}º maior entre as {total} janelas.",
            "- **Explicação do SACLA:**",
            *[f"  - {part.strip()}" for part in str(case["explicacao"]).split(" | ")],
        ]
    if case["caso"] != FALSE_ALARM:
        rules = "sim" if case["regras"] else "não"
        lines.append(
            f"- **Outros detectores:** o Isolation Forest detecta em "
            f"{round(case['isolation_forest'] * n_seeds)} de {n_seeds} sementes; regras: "
            f"{rules}; IF ∪ regras: {round(case['if_mais_regras'] * n_seeds)} de {n_seeds}."
        )
    if panel and case["caso"] != MISSED:
        lines.append(
            f'- **No painel:** fonte "{panel}" → Alertas → usuário {case["usuario"]}, '
            f"{case['episodio_inicio']}."
        )
    return lines


def _span(start: str, end: str) -> str:
    """'25/03/2026 16:35' e '25/03/2026 16:40' -> '25/03/2026, das 16:35 às 16:40'."""
    if start == end:
        return f"{start[:10]}, às {start[-5:]}"
    return f"{start[:10]}, das {start[-5:]} às {end[-5:]}"


def _windows(count: int) -> str:
    return f"{count} janela" + ("" if count == 1 else "s")


def _num(value: float, digits: int) -> str:
    return f"{value:.{digits}f}".replace(".", ",")


def _pct(value: float) -> str:
    return f"{100 * value:.1f}%".replace(".", ",")


def _int(value: int) -> str:
    return f"{value:,}".replace(",", ".")
