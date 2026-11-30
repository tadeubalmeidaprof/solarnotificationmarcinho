from decimal import Decimal, ROUND_HALF_UP


def to_decimal(value) -> Decimal:
    if value is None:
        return Decimal("0")

    if isinstance(value, Decimal):
        return value

    text = str(value).strip().replace(",", ".")

    if not text:
        return Decimal("0")

    return Decimal(text)


def round_money(value: Decimal) -> Decimal:
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def br_number(value, decimals: int = 1) -> str:
    try:
        return (
            f"{float(value):,.{decimals}f}"
            .replace(",", "X")
            .replace(".", ",")
            .replace("X", ".")
        )
    except (TypeError, ValueError):
        return "0,0"


# A SolisCloud devolve energia com unidade variável: o número em
# "monthEnergy" vem acompanhado de "monthEnergyStr" ("kWh", "MWh" ou "GWh").
# Ex.: 1.11 + "MWh" = 1110 kWh. Ignorar a unidade fazia o mês aparecer como
# "1.11 kWh" assim que passava de 1.000 kWh.
_ENERGY_UNIT_TO_KWH = {"wh": 0.001, "kwh": 1.0, "mwh": 1000.0, "gwh": 1_000_000.0}


def energy_kwh(record: dict, field: str) -> float | None:
    """Lê um campo de energia da Solis (dayEnergy, monthEnergy...) em kWh."""
    if not isinstance(record, dict):
        return None
    raw = record.get(field)
    if raw is None or str(raw).strip() == "":
        return None
    try:
        value = float(str(raw).replace(",", "."))
    except (TypeError, ValueError):
        return None
    unit = str(record.get(f"{field}Str") or "kWh").strip().lower()
    factor = _ENERGY_UNIT_TO_KWH.get(unit)
    if factor is None:
        raise ValueError(f"Unidade de energia desconhecida em {field}Str: {unit!r}")
    return round(value * factor, 3)
