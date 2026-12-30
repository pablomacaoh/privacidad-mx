from datetime import date
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import plazos_arco  # noqa: E402


def test_federal_holidays_2026_art74():
    holidays = plazos_arco.mx_federal_holidays(2026)
    expected = {
        date(2026, 1, 1),   # Año Nuevo
        date(2026, 2, 2),   # 1er lunes de febrero (Constitución)
        date(2026, 3, 16),  # 3er lunes de marzo (Benito Juárez)
        date(2026, 5, 1),   # Día del Trabajo
        date(2026, 9, 16),  # Independencia
        date(2026, 11, 16), # 3er lunes de noviembre (Revolución)
        date(2026, 12, 25), # Navidad
    }
    assert holidays == expected
    assert date(2026, 10, 1) not in holidays


def test_presidential_transition_holiday_every_six_years():
    assert date(2024, 10, 1) in plazos_arco.mx_federal_holidays(2024)
    assert date(2030, 10, 1) in plazos_arco.mx_federal_holidays(2030)
    assert date(2027, 10, 1) not in plazos_arco.mx_federal_holidays(2027)


def test_add_business_days_skips_weekends_and_holidays():
    # Friday 2026-01-30 + 1 business day skips Sat 31, Sun Feb 1, Mon Feb 2 (holiday) -> Tue 2026-02-03
    assert plazos_arco.add_business_days(date(2026, 1, 30), 1) == date(2026, 2, 3)


def test_arco_deadlines_full_schedule():
    # Submitted 2026-04-20 (Monday). May 1 (Friday) is a holiday.
    # 20 business days from 2026-04-20:
    # Apr 21-24 (4), Apr 27-30 (4 -> 8), May 4-8 (5 -> 13), May 11-15 (5 -> 18), May 18-19 (2 -> 20)
    schedule = plazos_arco.calculate_arco_deadlines(
        submitted=date(2026, 4, 20),
        approved=date(2026, 5, 19),
    )
    assert schedule["submitted"] == "2026-04-20"
    assert schedule["response_due_20d"] == "2026-05-19"
    assert schedule["extension_max_40d"] == "2026-06-16"
    assert schedule["execution_due_15d"] == "2026-06-09"
    assert schedule["sabg_escalation_due_15d"] == "2026-06-09"


def test_cli_json_output():
    proc = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "plazos_arco.py"), "--submitted", "2026-04-20", "--json"],
        capture_output=True,
        text=True,
        check=True,
    )
    payload = json.loads(proc.stdout)
    assert payload["response_due_20d"] == "2026-05-19"
    assert payload["sabg_escalation_due_15d"] == "2026-06-09"
