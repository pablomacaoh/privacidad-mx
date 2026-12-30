#!/usr/bin/env python3
"""Deterministic Mexican ARCO deadline calculator under the March 20, 2025 LFPDPPP.

Counts Mexican business days (dias habiles) excluding Saturdays, Sundays, and
mandatory federal holidays defined in Article 74 of Mexico's Ley Federal del Trabajo.
"""

from __future__ import annotations

import argparse
from datetime import date, timedelta
import json
import sys


def _nth_weekday_of_month(year: int, month: int, weekday: int, n: int) -> date:
    """Return the n-th occurrence (1-indexed) of weekday (0=Mon..6=Sun) in month."""
    first = date(year, month, 1)
    offset = (weekday - first.weekday()) % 7
    return first + timedelta(days=offset + (n - 1) * 7)


def mx_federal_holidays(year: int) -> set[date]:
    """Return mandatory Mexican federal holidays under LFT Art. 74 for a given year."""
    holidays = {
        date(year, 1, 1),                      # Ano Nuevo
        _nth_weekday_of_month(year, 2, 0, 1),  # Primer lunes de febrero (Constitucion)
        _nth_weekday_of_month(year, 3, 0, 3),  # Tercer lunes de marzo (Benito Juarez)
        date(year, 5, 1),                      # Dia del Trabajo
        date(year, 9, 16),                     # Independencia de Mexico
        _nth_weekday_of_month(year, 11, 0, 3), # Tercer lunes de noviembre (Revolucion)
        date(year, 12, 25),                    # Navidad
    }
    # Oct 1 every 6 years for presidential transition (2024, 2030, 2036, ...)
    if year >= 2024 and (year - 2024) % 6 == 0:
        holidays.add(date(year, 10, 1))
    return holidays


def is_business_day(day: date) -> bool:
    """Return True if day is a Mexican business day (Mon-Fri, non-Art. 74 holiday)."""
    if day.weekday() >= 5:
        return False
    return day not in mx_federal_holidays(day.year)


def add_business_days(start: date, count: int) -> date:
    """Advance start by count Mexican business days (starting the next business day)."""
    if count < 0:
        raise ValueError("count must be non-negative")
    current = start
    added = 0
    while added < count:
        current += timedelta(days=1)
        if is_business_day(current):
            added += 1
    return current


def calculate_arco_deadlines(
    submitted: date,
    approved: date | None = None,
) -> dict[str, str | None]:
    """Compute statutory LFPDPPP (2025) deadlines in Mexican business days."""
    day_1_start = add_business_days(submitted, 1)
    response_due_20d = add_business_days(submitted, 20)
    extension_max_40d = add_business_days(submitted, 40)
    execution_due_15d = add_business_days(approved, 15) if approved else None
    sabg_escalation_due_15d = add_business_days(response_due_20d, 15)

    return {
        "submitted": submitted.isoformat(),
        "day_1_start": day_1_start.isoformat(),
        "response_due_20d": response_due_20d.isoformat(),
        "extension_max_40d": extension_max_40d.isoformat(),
        "approved_notified": approved.isoformat() if approved else None,
        "execution_due_15d": execution_due_15d.isoformat() if execution_due_15d else None,
        "sabg_escalation_due_15d": sabg_escalation_due_15d.isoformat(),
    }


def _parse_iso_date(raw: str) -> date:
    try:
        return date.fromisoformat(raw)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"Invalid YYYY-MM-DD date: {raw}") from exc


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Calculate statutory Mexican LFPDPPP (2025) ARCO deadlines."
    )
    parser.add_argument(
        "--submitted",
        type=_parse_iso_date,
        default=date.today(),
        help="Submission date in YYYY-MM-DD format (defaults to today).",
    )
    parser.add_argument(
        "--approved",
        type=_parse_iso_date,
        default=None,
        help="Optional controller approval notification date in YYYY-MM-DD format.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output machine-readable JSON.",
    )
    args = parser.parse_args(argv)

    result = calculate_arco_deadlines(args.submitted, args.approved)
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"Solicitud enviada:                 {result['submitted']}")
        print(f"Dia habil 1 de computo:            {result['day_1_start']}")
        print(f"Limite respuesta (20 dias hab.):   {result['response_due_20d']}")
        print(f"Prorroga maxima (40 dias hab.):    {result['extension_max_40d']}")
        if result["execution_due_15d"]:
            print(f"Limite ejecucion (15 dias hab.):   {result['execution_due_15d']}")
        print(f"Ventana queja SABG (15 dias hab.): {result['sabg_escalation_due_15d']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
