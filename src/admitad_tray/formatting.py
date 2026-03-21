from .models import BalanceSnapshot


def _trim_decimal(value: float) -> str:
    if value.is_integer():
        return str(int(value))
    return f"{value:.1f}".rstrip("0").rstrip(".")


def format_tray_balance(balance: float) -> str:
    if balance < 1000:
        return str(int(round(balance)))

    thousands = balance / 1000
    if thousands >= 100:
        return f"{int(thousands):d}k"

    compact = f"{thousands:.1f}".rstrip("0").rstrip(".")
    return f"{compact.replace('.', ',')}k"


def format_money(value: float) -> str:
    return f"{value:.2f}"


def format_tooltip(snapshot: BalanceSnapshot) -> str:
    lines = [
        f"Сегодня: {format_money(snapshot.today)}",
        f"В обработке: {format_money(snapshot.processing)}",
        f"Ожидают: {format_money(snapshot.stalled)}",
        f"К снятию: {format_money(snapshot.balance)}",
    ]
    return "\n".join(lines)
