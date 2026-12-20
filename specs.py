"""Аварийная диагностика скважины. Вариант Б, N = 33."""

W_CRITICAL: float = 85.0
W_EMERGENCY: float = 98.0
DP_MIN_ACTIVE: float = 0.5
J_NORM_DEFAULT: float = 6.75


def validate_telemetry(q_liq: float, w_pct: float,
                       p_res: float, p_bhp: float) -> bool:
    """Проверяет границы четырёх показаний включительно.

    Args:
        q_liq (float): Дебит жидкости, 0..1000 м³/сут.
        w_pct (float): Обводнённость, 0..100 %.
        p_res (float): Пластовое давление, 5..60 МПа.
        p_bhp (float): Забойное давление, 1..60 МПа.
    Returns:
        bool: True, если все показания допустимы, иначе False.
    """
    ...  # Спецификация без реализации.


def calc_hydraulics(q_liq: float, p_res: float,
                    p_bhp: float) -> tuple[float, float]:
    """Вычисляет dP = Pпл - Pзаб и J = Qж / dP.

    Args:
        q_liq (float): Дебит жидкости, м³/сут.
        p_res (float): Пластовое давление, МПа.
        p_bhp (float): Забойное давление, МПа.
    Returns:
        tuple[float, float]: dP (МПа) и J (м³/(сут·МПа)).
        При dP <= 0 деление пропускается, J = 0.0.
    """
    drawdown = p_res - p_bhp
    prod_index = q_liq / drawdown if drawdown > 0 else 0.0
    return drawdown, prod_index


def determine_status_code(
    drawdown: float, w_pct: float, prod_index: float,
    j_norm: float = J_NORM_DEFAULT
) -> str:
    """Возвращает код по первому выполненному условию.

    Сначала проверяется dP. При dP > 0.5 и W >= 98.0 %
    код CRITICAL_WATER имеет приоритет над WATERED.

    Args:
        drawdown (float): Депрессия, МПа.
        w_pct (float): Обводнённость, %.
        prod_index (float): Продуктивность, м³/(сут·МПа).
        j_norm (float): Норматив продуктивности в тех же единицах.
    Returns:
        str: BLOWOUT, IDLE, CRITICAL_WATER, WATERED,
        CLOGGED или NORMAL.
    """
    if drawdown < 0:
        return "BLOWOUT"
    if drawdown <= DP_MIN_ACTIVE:
        return "IDLE"
    if w_pct >= W_EMERGENCY:
        return "CRITICAL_WATER"
    if w_pct >= W_CRITICAL:
        return "WATERED"
    if prod_index < j_norm:
        return "CLOGGED"
    return "NORMAL"


def route_dispatcher_action(status_code: str) -> str:
    """Сопоставляет коду команду диспетчеру через match-case.

    Args:
        status_code (str): Один из шести кодов состояния.
    Returns:
        str: Текст команды для диспетчера.
    """
    ...  # Спецификация без реализации.


if __name__ == "__main__":
    q, w, p_res, p_bhp = 92.0, 35.0, 23.5, 20.0
    dp, j = calc_hydraulics(q, p_res, p_bhp)
    print(f"Qж = {q} м³/сут, W = {w} %, J_norm = {J_NORM_DEFAULT}")
    print(f"Pпл = {p_res} МПа, Pзаб = {p_bhp} МПа")
    print(f"dP = {dp:.2f} МПа, J = {j:.2f} м³/(сут·МПа)")
    print("Код:", determine_status_code(dp, w, j))
    print("При W = 98.0 %:", determine_status_code(dp, 98.0, j))
    help(calc_hydraulics)
