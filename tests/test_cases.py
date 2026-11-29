"""Casos de alerta para a apresentação (D57): regra de seleção, sinalizações e texto."""

from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from evaluation.cases import (
    DETECTED,
    DETECTORS,
    FALSE_ALARM,
    MISSED,
    CaseInputs,
    cases_markdown,
    check_report,
    scoreboard,
    seed_flags,
    select_cases,
)
from evaluation.confirmatory import scenario_rates
from evaluation.experiment import ID_COLUMNS
from sacla.config import ConfigError

TZ = "America/Sao_Paulo"
MIN = 60_000
START = 1_774_252_800_000  # 2026-03-23T08:00Z
ORDER = ["alta", "media", "baixa"]


def scenario(sid: int, kind: str, intensity: str, user: str, minute: int, **extra: object) -> dict:
    row = {
        "scenario_id": sid,
        "user": user,
        "role": "atendente",
        "type": kind,
        "intensity": intensity,
        "novel": kind == "leitura_atipica",
        "split": "test",
        "network": "lan",
        "start_ms": START + minute * MIN,
        "end_ms": START + (minute + 3) * MIN,
        "statements": 1,
        "failed_logins": 0,
        "params": '{"rows": 500}',
    }
    row.update(extra)
    return row


def episode(number: int, user: str, score: float, ids: str, kinds: str) -> dict:
    return {
        "episodio": number,
        "usuario": user,
        "inicio": "2026-03-23T05:00-0300",
        "fim": "2026-03-23T05:05-0300",
        "janelas": 1,
        "score_max": score,
        "posicao": number,
        "explicacao": "linhas afetadas: 500 | horário incomum",
        "tem_cenario": bool(ids),
        "tipos": kinds,
        "cenarios": ids,
    }


def window(user: str, minute: int, ids: str, s0: float, s1: float, rule: bool) -> dict:
    return {
        "user": user,
        "window_start_ms": START + minute * MIN,
        "window_end_ms": START + (minute + 5) * MIN,
        "window_start_local": "",
        "split": "test",
        "label": int(bool(ids)),
        "anomaly_type": "",
        "intensity": "",
        "novel": False,
        "scenario_ids": ids,
        "score_seed0": s0,
        "score_seed1": s1,
        "regra_any": rule,
    }


@pytest.fixture
def inputs() -> CaseInputs:
    manifest = pd.DataFrame(
        [
            scenario(1, "volume_alto", "alta", "u1", 0),
            scenario(2, "volume_alto", "baixa", "u1", 30),
            scenario(3, "rajada", "alta", "u2", 60),  # não detectado, alta
            scenario(4, "rajada", "media", "u2", 10),  # não detectado, começa antes
            scenario(5, "leitura_atipica", "alta", "u4", 90),
        ]
    )
    episodes = pd.DataFrame(
        [
            episode(1, "u1", 0.70, "1", "volume_alto"),
            episode(2, "u1", 0.80, "2", "volume_alto"),
            episode(3, "u3", 0.90, "", ""),
            episode(4, "u3", 0.60, "", ""),
            episode(5, "u4", 0.65, "5", "leitura_atipica"),
        ]
    )
    scores = pd.DataFrame(
        [
            window("u1", 0, "1", 0.70, 0.70, True),
            window("u1", 30, "2", 0.80, 0.40, False),
            window("u2", 60, "3", 0.50, 0.50, False),
            window("u2", 10, "4", 0.30, 0.30, True),
            window("u3", 20, "", 0.90, 0.90, False),
            window("u3", 40, "", 0.60, 0.40, False),
            window("u4", 90, "5", 0.65, 0.65, False),
        ]
    )
    return CaseInputs(
        run_id="sim-teste",
        seed=0,
        threshold=0.55,
        flagged_windows=5,
        episodes=episodes,
        scores=scores,
        seeds=[0, 1],
        thresholds=[0.55, 0.60],
        manifest=manifest,
    )


def rates_of(inputs: CaseInputs) -> pd.DataFrame:
    flags = seed_flags(inputs.scores, inputs.seeds, inputs.thresholds)
    return scenario_rates(inputs.scores[ID_COLUMNS], flags, inputs.manifest)


def test_seed_flags_use_each_seed_threshold_and_union_with_rules() -> None:
    scores = pd.DataFrame(
        {"score_seed0": [0.50, 0.60], "score_seed1": [0.50, 0.60], "regra_any": [1, 0]}
    )
    flags = seed_flags(scores, [0, 1], [0.55, 0.45])
    assert flags["isolation_forest"].tolist() == [[False, True], [True, True]]
    assert flags["regras"].tolist() == [[True], [False]]
    assert flags["if_mais_regras"].tolist() == [[True, True], [True, True]]


def test_detected_case_is_highest_score_episode_of_each_type(inputs: CaseInputs) -> None:
    cases = select_cases(inputs, rates_of(inputs), ORDER, TZ)
    detected = cases[cases["caso"] == DETECTED].set_index("cenario")
    assert set(detected.index) == {2, 5}  # volume alto: episódio 2 (0,80), não o 1 (0,70)
    assert detected.loc[2, "episodio"] == 2
    assert detected.loc[2, "tipo"] == "volume alto"
    # O inédito vem por último entre os detectados.
    assert cases[cases["caso"] == DETECTED]["cenario"].tolist() == [2, 5]


def test_tie_in_score_picks_lowest_episode_number(inputs: CaseInputs) -> None:
    inputs.episodes.loc[inputs.episodes["episodio"] == 1, "score_max"] = 0.80
    cases = select_cases(inputs, rates_of(inputs), ORDER, TZ)
    case = cases[(cases["caso"] == DETECTED) & (cases["tipo"] == "volume alto")].iloc[0]
    assert case["episodio"] == 1 and case["cenario"] == 1


def test_false_alarm_is_highest_score_episode_without_scenario(inputs: CaseInputs) -> None:
    cases = select_cases(inputs, rates_of(inputs), ORDER, TZ)
    false_alarm = cases[cases["caso"] == FALSE_ALARM].iloc[0]
    assert false_alarm["episodio"] == 3 and false_alarm["usuario"] == "u3"
    assert false_alarm["cenario"] == ""


def test_missed_case_prefers_higher_intensity_then_earlier_start(inputs: CaseInputs) -> None:
    cases = select_cases(inputs, rates_of(inputs), ORDER, TZ)
    missed = cases[cases["caso"] == MISSED].iloc[0]
    assert missed["cenario"] == 3  # alta vence média, mesmo começando depois
    assert missed["escore"] == pytest.approx(0.50)
    assert missed["posicao"] == 6  # 0,90 0,80 0,70 0,65 0,60 > 0,50
    # Empate de intensidade: o que começa primeiro.
    inputs.manifest.loc[inputs.manifest["scenario_id"] == 4, "intensity"] = "alta"
    cases = select_cases(inputs, rates_of(inputs), ORDER, TZ)
    assert cases[cases["caso"] == MISSED].iloc[0]["cenario"] == 4


def test_detection_rates_per_case(inputs: CaseInputs) -> None:
    cases = select_cases(inputs, rates_of(inputs), ORDER, TZ).set_index("cenario")
    # Cenário 2: 0,80 ≥ 0,55 na semente 0, 0,40 < 0,60 na semente 1; sem regra.
    assert cases.loc[2, "isolation_forest"] == pytest.approx(0.5)
    assert cases.loc[2, "regras"] == 0.0
    # Cenário 3 (não detectado): 0,50 abaixo dos dois limiares e sem regra.
    assert cases.loc[3, "isolation_forest"] == 0.0
    assert cases.loc[3, "if_mais_regras"] == 0.0


def test_check_report_rejects_scores_that_do_not_reproduce_it(inputs: CaseInputs) -> None:
    flags = seed_flags(inputs.scores, inputs.seeds, inputs.thresholds)
    check_report(inputs, flags)  # 5 janelas e os cenários 1, 2 e 5, como os episódios
    inputs.flagged_windows = 4
    with pytest.raises(ConfigError):
        check_report(inputs, flags)


def test_markdown_states_descriptive_nature_and_selection_rule(inputs: CaseInputs) -> None:
    rates = rates_of(inputs)
    board = scoreboard(rates, {1, 2, 5})
    assert set(DETECTORS) <= set(board.columns)
    text = cases_markdown(inputs, select_cases(inputs, rates, ORDER, TZ), board, TZ, "Painel X")
    assert "Análise descritiva (D57)" in text
    assert "Regra de seleção" in text
    assert "### 1. Volume alto (baixa) — detectado" in text
    assert "rede local" in text and "linhas: 500" in text
    assert "1 janela)" in text
    assert 'fonte "Painel X"' in text
    assert np.isfinite(board["isolation_forest"]).all()
