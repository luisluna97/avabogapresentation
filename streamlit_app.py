import unicodedata

import altair as alt
import pandas as pd
import streamlit as st


st.set_page_config(page_title="Operational & Cost Overview", layout="wide")


LANGS = {
    "en": {
        "title": "Operational and Cost Overview",
        "subtitle": "10-minute slots, flight simultaneity and workforce costs",
        "flight_chart": "Flight simultaneity",
        "flight_selector": "View",
        "flight_on_ground": "On ground",
        "flight_in_service": "In service",
        "flight_peak_day": "Peak day",
        "flight_slots": "Flights per slot (10 min)",
        "flight_category": "Aircraft group",
        "flight_no_data": "No flight data to display.",
        "people_chart": "Workforce intensity",
        "people_selector": "Detail",
        "people_total": "Total",
        "people_by_role": "By team",
        "people_category": "Teams",
        "people_unique": "Unique people",
        "people_no_data": "No headcount data to display.",
        "kpi_total_events": "Flight events (week)",
        "kpi_peak_solo": "Peak on ground",
        "kpi_peak_service": "Peak in service",
        "kpi_people_slots": "Person-slots (week)",
        "summary_flights": "Monthly flight overview",
        "summary_flights_total": "Estimated flights (month)",
        "summary_group": "By aircraft group",
        "summary_tst": "By TST/PNT",
        "summary_people": "Headcount summary",
        "summary_shift": "By shift",
        "summary_hour": "By hour",
        "summary_role": "By function",
        "summary_cost": "Cost outlook",
        "cost_week": "Weekly cost",
        "cost_month": "Monthly cost",
        "cost_per_hour": "Average cost per hour",
        "cost_per_hc": "Weighted FTE cost",
        "cost_by_group": "Cost by function",
        "tooltip_time": "Time",
        "tooltip_qty": "Qty",
        "tooltip_cost": "Cost",
        "tooltip_role": "Function",
        "tooltip_flights": "Flights",
        "missing_flights": "Flight file not found or empty.",
        "missing_head": "Headcount file not found or empty.",
    },
    "pt": {
        "title": "Visao Operacional e de Custos",
        "subtitle": "Slots de 10 minutos, simultaneidade de voos e custos de HC",
        "flight_chart": "Simultaneidade de voos",
        "flight_selector": "Visualizacao",
        "flight_on_ground": "Em solo",
        "flight_in_service": "Em atendimento",
        "flight_peak_day": "Dia de pico",
        "flight_slots": "Voos por slot (10 min)",
        "flight_category": "Grupo de aeronave",
        "flight_no_data": "Sem dados de voos para exibir.",
        "people_chart": "Intensidade de headcount",
        "people_selector": "Detalhe",
        "people_total": "Total",
        "people_by_role": "Por equipe",
        "people_category": "Equipes",
        "people_unique": "Pessoas unicas",
        "people_no_data": "Sem dados de headcount para exibir.",
        "kpi_total_events": "Eventos de voo (semana)",
        "kpi_peak_solo": "Pico em solo",
        "kpi_peak_service": "Pico em atendimento",
        "kpi_people_slots": "Pessoa-slots (semana)",
        "summary_flights": "Visao mensal de voos",
        "summary_flights_total": "Voos estimados (mes)",
        "summary_group": "Por grupo de aeronave",
        "summary_tst": "Por TST/PNT",
        "summary_people": "Resumo de headcount",
        "summary_shift": "Por turno",
        "summary_hour": "Por hora",
        "summary_role": "Por funcao",
        "summary_cost": "Resumo de custos",
        "cost_week": "Custo semanal",
        "cost_month": "Custo mensal",
        "cost_per_hour": "Custo medio por hora",
        "cost_per_hc": "Custo medio ponderado FTE",
        "cost_by_group": "Custo por funcao",
        "tooltip_time": "Hora",
        "tooltip_qty": "Quantidade",
        "tooltip_cost": "Custo",
        "tooltip_role": "Funcao",
        "tooltip_flights": "Voos",
        "missing_flights": "Arquivo de voos ausente ou vazio.",
        "missing_head": "Arquivo de headcount ausente ou vazio.",
    },
    "es": {
        "title": "Vision Operativa y de Costos",
        "subtitle": "Intervalos de 10 minutos, simultaneidad y costos",
        "flight_chart": "Simultaneidad de vuelos",
        "flight_selector": "Vista",
        "flight_on_ground": "En tierra",
        "flight_in_service": "En servicio",
        "flight_peak_day": "Dia pico",
        "flight_slots": "Vuelos por intervalo (10 min)",
        "flight_category": "Grupo de aeronave",
        "flight_no_data": "Sin datos de vuelos para mostrar.",
        "people_chart": "Intensidad de personal",
        "people_selector": "Detalle",
        "people_total": "Total",
        "people_by_role": "Por equipo",
        "people_category": "Equipos",
        "people_unique": "Personas unicas",
        "people_no_data": "Sin datos de personal para mostrar.",
        "kpi_total_events": "Eventos de vuelo (semana)",
        "kpi_peak_solo": "Pico en tierra",
        "kpi_peak_service": "Pico en servicio",
        "kpi_people_slots": "Personas-intervalos (semana)",
        "summary_flights": "Resumen mensual de vuelos",
        "summary_flights_total": "Vuelos estimados (mes)",
        "summary_group": "Por grupo de aeronave",
        "summary_tst": "Por TST/PNT",
        "summary_people": "Resumen de personal",
        "summary_shift": "Por turno",
        "summary_hour": "Por hora",
        "summary_role": "Por funcion",
        "summary_cost": "Resumen de costos",
        "cost_week": "Costo semanal",
        "cost_month": "Costo mensual",
        "cost_per_hour": "Costo medio por hora",
        "cost_per_hc": "Costo medio ponderado FTE",
        "cost_by_group": "Costo por funcion",
        "tooltip_time": "Hora",
        "tooltip_qty": "Cantidad",
        "tooltip_cost": "Costo",
        "tooltip_role": "Funcion",
        "tooltip_flights": "Vuelos",
        "missing_flights": "Archivo de vuelos ausente o vacio.",
        "missing_head": "Archivo de personal ausente o vacio.",
    },
}


def tr(key: str) -> str:
    lang = st.session_state.get("_lang", "en")
    return LANGS.get(lang, LANGS["en"]).get(key, key)


with st.sidebar:
    choice = st.selectbox("Language / Idioma / Idioma", ["English", "Portugues", "Espanol"], index=0)
    st.session_state["_lang"] = {"English": "en", "Portugues": "pt", "Espanol": "es"}[choice]


@st.cache_data(show_spinner=True)
def read_excel(path: str, sheet: int | str | None = 0) -> pd.DataFrame:
    return pd.read_excel(path, sheet_name=sheet, engine="openpyxl")


def normalize_token(value: str) -> str:
    if not isinstance(value, str):
        return ""
    decomposed = unicodedata.normalize("NFD", value)
    without_accents = "".join(ch for ch in decomposed if unicodedata.category(ch) != "Mn")
    filtered = "".join(
        ch for ch in without_accents if ch.isalnum() or ch in {" ", "_", "-"}
    )
    return filtered.lower().strip()


def find_col(columns: list[str], candidates: list[str]) -> str | None:
    normalized_map = {normalize_token(col): col for col in columns}
    for cand in candidates:
        cand_norm = normalize_token(cand)
        if cand_norm in normalized_map:
            return normalized_map[cand_norm]
    for col in columns:
        col_norm = normalize_token(col)
        for cand in candidates:
            if normalize_token(cand) in col_norm:
                return col
    return None


def coerce_datetime(series: pd.Series) -> pd.Series:
    return pd.to_datetime(series, errors="coerce")


def coerce_bool(series: pd.Series) -> pd.Series:
    normalized = series.astype(str).apply(normalize_token)
    truthy = {"1", "true", "t", "sim", "yes", "y", "s", "em atendimento", "atendimento", "service", "en servicio"}
    falsy = {"0", "false", "f", "nao", "nao", "no", "n", "none", "nan", "em solo", "solo", "ground", "tierra"}
    return normalized.apply(lambda v: True if v in truthy else (False if v in falsy else pd.NA))


def ensure_10min_grid(df: pd.DataFrame, time_col: str, qty_col: str | None = None, group_cols: list[str] | None = None) -> pd.DataFrame:
    if group_cols is None:
        group_cols = []
    work = df.copy()
    work[time_col] = coerce_datetime(work[time_col])
    work = work.dropna(subset=[time_col])
    if qty_col and qty_col in work.columns:
        work[qty_col] = pd.to_numeric(work[qty_col], errors="coerce").fillna(0)
    else:
        qty_col = "__qty__"
        work[qty_col] = 1
    work["slot_10"] = work[time_col].dt.floor("10min")
    agg_cols = ["slot_10"] + group_cols
    aggregated = work.groupby(agg_cols, dropna=False)[qty_col].sum().reset_index()
    return aggregated.rename(columns={qty_col: "qtd"})


def concat_flights(series: pd.Series, limit: int = 8) -> str:
    unique_ids = pd.unique(series.dropna().astype(str))[:limit]
    return ", ".join(unique_ids)


def format_table(df: pd.DataFrame, time_columns: list[str] | None = None) -> pd.DataFrame:
    formatted = df.copy()
    if time_columns:
        for col in time_columns:
            if col in formatted.columns:
                formatted[col] = pd.to_datetime(formatted[col], errors="coerce").dt.strftime("%H:%M")
                formatted[col] = formatted[col].replace("NaT", "").fillna("")
    numeric_cols = formatted.select_dtypes(include="number").columns
    for col in numeric_cols:
        formatted[col] = formatted[col].fillna(0).round().astype(int)
    return formatted


def build_day_slots(day) -> pd.DatetimeIndex:
    base = pd.Timestamp(day)
    return pd.date_range(start=base, periods=24 * 6, freq="10min")


def align_day_dataframe(df: pd.DataFrame, value_cols: list[str], day) -> pd.DataFrame:
    grid = pd.DataFrame({"slot_10": build_day_slots(day)})
    merged = grid.merge(df, on="slot_10", how="left")
    for col in value_cols:
        if col in merged.columns:
            merged[col] = merged[col].fillna(0)
    return merged


def expand_category_day(
    df: pd.DataFrame,
    category_col: str,
    categories: list[str],
    day,
    value_cols: list[str],
    text_cols: list[str] | None = None,
) -> pd.DataFrame:
    text_cols = text_cols or []
    grid_index = pd.MultiIndex.from_product(
        [build_day_slots(day), categories], names=["slot_10", category_col]
    )
    indexed = df.set_index(["slot_10", category_col])
    expanded = indexed.reindex(grid_index).reset_index()
    for col in value_cols:
        if col in expanded.columns:
            expanded[col] = expanded[col].fillna(0)
    for col in text_cols:
        if col in expanded.columns:
            expanded[col] = expanded[col].fillna("")
    return expanded


def aggregate_hourly_max(
    df: pd.DataFrame,
    category_col: str,
    value_cols: list[str],
    text_cols: list[str] | None = None,
) -> pd.DataFrame:
    text_cols = text_cols or []
    work = df.copy()
    work["hour"] = work["slot_10"].dt.floor("H")
    agg_dict: dict[str, str | callable] = {col: "max" for col in value_cols}

    def unique_concat(series: pd.Series) -> str:
        values = {str(v).strip() for v in series if isinstance(v, str) and v}
        return ", ".join(sorted(values))

    for col in text_cols:
        agg_dict[col] = unique_concat

    aggregated = work.groupby(["hour", category_col], as_index=False).agg(agg_dict)
    for col in text_cols:
        if col in aggregated.columns:
            aggregated[col] = aggregated[col].fillna("")
    return aggregated


def format_currency(df: pd.DataFrame, columns: list[str], decimals: int = 0) -> pd.DataFrame:
    formatted = df.copy()
    for col in columns:
        if col in formatted.columns:
            formatted[col] = formatted[col].apply(
                lambda v: f"R$ {v:,.{decimals}f}" if pd.notna(v) else "R$ 0"
            )
    return formatted


def add_total_row(df: pd.DataFrame, numeric_cols: list[str], label_col: str | None = None, label: str = "Total") -> pd.DataFrame:
    totals = {}
    for col in df.columns:
        if col in numeric_cols:
            totals[col] = df[col].sum()
        else:
            totals[col] = ""
    if label_col and label_col in df.columns:
        totals[label_col] = label
    return pd.concat([df, pd.DataFrame([totals])], ignore_index=True)


st.title(tr("title"))
st.caption(tr("subtitle"))


HEAD_PATH = "HeadCount aberto por 10min.xlsx"
MALHA_PATH = "Malha BOG.xlsx"
HC_COST_PATH = "TABELA DE VALOR DO HC.xlsx"
WEEKS_IN_MONTH = 4.3

try:
    df_head = read_excel(HEAD_PATH, 0)
except Exception:
    df_head = pd.DataFrame()

head_proc = pd.DataFrame()

try:
    df_malha = read_excel(MALHA_PATH, 0)
except Exception:
    df_malha = pd.DataFrame()

try:
    df_custos = read_excel(HC_COST_PATH, 0)
except Exception:
    df_custos = pd.DataFrame()

try:
    df_bog = pd.read_csv("BOG.csv", sep=";")
except Exception:
    df_bog = pd.DataFrame()


cols_head = df_head.columns.tolist()
cols_malha = df_malha.columns.tolist()
cols_custos = df_custos.columns.tolist()

head_time_col = find_col(cols_head, ["LISTDATES", "LISTDATE", "LISTDATE INICIO", "DATE LISTDATES"])
head_role_col = find_col(cols_head, ["GRUPO", "FUNCAO", "CARGO"])
head_qty_col = find_col(cols_head, ["QUANTIDADE", "QTD", "FTE"])
head_shift_col = find_col(cols_head, ["PERIODO", "TURNO"])
head_index_col = find_col(cols_head, ["INDICE", "NDICE", "ID", "COD", "ID COLABORADOR"])

malha_time_col = find_col(cols_malha, ["LISTDATE", "LISTDATES", "LISTDDATE", "DATA DO LISTDATE"])
malha_voo_col = find_col(cols_malha, ["DEP FLT NUMBER", "VOO", "FLIGHT", "NUMVOO"])
malha_solo_col = find_col(cols_malha, ["CLASSIFICACAO DE SOLO", "CLASSIFICACAO SOLO"])
malha_atend_col = find_col(cols_malha, ["CLASSIFICACAO ATENDIMENTO", "ATENDIMENTO"])
malha_tstpnt_col = find_col(cols_malha, ["TST/PNT", "TST_PNT"])
malha_grupo_col = find_col(cols_malha, ["GRUPO", "GRUPO AJ", "GRUPO AERONAVE"])

cost_role_col = find_col(cols_custos, ["GRUPO", "FUNCAO", "CARGO"])
cost_per_hour_col = find_col(cols_custos, ["VALOR DA HORA", "CUSTO HORA", "CUSTO POR HORA"])
cost_fte_col = find_col(cols_custos, ["VALOR FTE", "CUSTO FTE"])


flight_detail = pd.DataFrame()
flight_summary_slots = pd.DataFrame()
flight_peak_day = None

if not df_malha.empty and malha_time_col:
    malha_proc = df_malha.copy()
    malha_proc[malha_time_col] = coerce_datetime(malha_proc[malha_time_col])
    malha_proc = malha_proc.dropna(subset=[malha_time_col])
    malha_proc[malha_time_col] = malha_proc[malha_time_col].apply(lambda d: d.replace(year=2025) if pd.notna(d) else d)
    malha_proc["slot_10"] = malha_proc[malha_time_col].dt.floor("10min")
    if malha_grupo_col and malha_grupo_col in malha_proc.columns:
        malha_proc["category"] = malha_proc[malha_grupo_col].astype(str)
    else:
        malha_proc["category"] = "TOTAL"

    if malha_voo_col and malha_voo_col in malha_proc.columns:
        malha_proc[malha_voo_col] = malha_proc[malha_voo_col].astype(str)
        flight_id_col = malha_voo_col
    else:
        malha_proc["__flight_id"] = malha_proc.index.astype(str)
        flight_id_col = "__flight_id"

    ground_tokens = {"emsolo", "solo", "onground", "ground", "chegada", "prechegada", "pre-chegada"}
    service_tokens = {"ematendimento", "atendimento", "service", "inservice"}

    if malha_solo_col and malha_solo_col in malha_proc.columns:
        tokens = malha_proc[malha_solo_col].astype(str).apply(normalize_token)
        malha_proc["__solo"] = tokens.apply(lambda t: t.replace("-", "").replace(" ", "") in ground_tokens)
    else:
        malha_proc["__solo"] = True

    if malha_atend_col and malha_atend_col in malha_proc.columns:
        tokens = malha_proc[malha_atend_col].astype(str).apply(normalize_token)
        malha_proc["__service"] = tokens.apply(lambda t: t.replace("-", "").replace(" ", "") in service_tokens)
    else:
        malha_proc["__service"] = False

    def build_flight_kind(mask_column: str, label: str) -> pd.DataFrame:
        subset = malha_proc[malha_proc[mask_column] == True].copy()
        if subset.empty:
            return pd.DataFrame(columns=["slot_10", "category", "voos", "desc", "kind"])
        counts = (
            subset.groupby(["slot_10", "category"]) [flight_id_col]
            .nunique()
            .reset_index(name="voos")
        )
        desc = (
            subset.groupby(["slot_10", "category"]) [flight_id_col]
            .apply(concat_flights)
            .reset_index(name="desc")
        )
        merged = counts.merge(desc, on=["slot_10", "category"], how="left")
        merged["kind"] = label
        merged["voos"] = merged["voos"].fillna(0).astype(int)
        merged["desc"] = merged["desc"].fillna("")
        return merged

    solo_detail = build_flight_kind("__solo", "on_ground")
    service_detail = build_flight_kind("__service", "in_service")
    flight_detail = pd.concat([solo_detail, service_detail], ignore_index=True)

    if not flight_detail.empty:
        flight_summary_slots = (
            flight_detail.groupby(["slot_10", "kind"], as_index=False)["voos"].sum()
        )
        total_by_day = (
            flight_summary_slots.groupby(flight_summary_slots["slot_10"].dt.date)["voos"].sum()
            .sort_values(ascending=False)
        )
        if not total_by_day.empty:
            flight_peak_day = total_by_day.index[0]


head_total_slots = pd.DataFrame()
head_role_slots = pd.DataFrame()
head_shift_slots = pd.DataFrame()
head_peak_day = None

staff_people_table = pd.DataFrame()
staff_cost_table = pd.DataFrame()
staff_cost_rates = pd.DataFrame()
total_staff_week_cost = total_staff_month_cost = avg_cost_hour = weighted_fte_cost = 0.0

if not df_bog.empty:
    staff_people_table = (
        df_bog.groupby("Cargo", as_index=False)["Quantidade"].sum()
    )
    staff_people_table["Quantidade"] = pd.to_numeric(staff_people_table["Quantidade"], errors="coerce").fillna(0).astype(int)

    cargo_map = {
        "supervisor de operacoes": "SUPERVISOR",
        "lider op": "LIDER",
        "asg limpeza": "LIMPEZA",
        "auxiliar de rampa": "AUX RAMPA",
        "operador de equipamentos": "OPERADOR",
    }

    staff_people_table["cargo_norm"] = staff_people_table["Cargo"].apply(normalize_token)
    staff_people_table["CostRole"] = staff_people_table["cargo_norm"].map(cargo_map)

    if not df_custos.empty and cost_role_col and cost_fte_col:
        cost_columns = [cost_role_col, cost_fte_col]
        if cost_per_hour_col and cost_per_hour_col in df_custos.columns:
            cost_columns.append(cost_per_hour_col)
        cost_lookup = df_custos[cost_columns].copy()
        for col in cost_columns:
            if col != cost_role_col:
                cost_lookup[col] = pd.to_numeric(cost_lookup[col], errors="coerce").fillna(0)
        cost_lookup["role_norm"] = cost_lookup[cost_role_col].apply(normalize_token)

        staff_cost_table = staff_people_table.merge(
            cost_lookup,
            left_on="CostRole",
            right_on=cost_role_col,
            how="left",
        )

        staff_cost_table["valor_fte"] = pd.to_numeric(
            staff_cost_table.get(cost_fte_col, 0), errors="coerce"
        ).fillna(0)
        staff_cost_table["valor_hora"] = pd.to_numeric(
            staff_cost_table.get(cost_per_hour_col, 0), errors="coerce"
        ).fillna(0)

        staff_cost_table["custo_mes"] = staff_cost_table["Quantidade"] * staff_cost_table["valor_fte"]

        total_staff_month_cost = staff_cost_table["custo_mes"].sum()
        total_staff_week_cost = total_staff_month_cost / WEEKS_IN_MONTH if total_staff_month_cost else 0.0
        total_people_cost = staff_cost_table["Quantidade"].sum()
        hour_weighted_sum = (staff_cost_table["valor_hora"] * staff_cost_table["Quantidade"]).sum()
        fte_weighted_sum = (staff_cost_table["valor_fte"] * staff_cost_table["Quantidade"]).sum()
        avg_cost_hour = hour_weighted_sum / total_people_cost if total_people_cost else 0.0
        weighted_fte_cost = fte_weighted_sum / total_people_cost if total_people_cost else 0.0

        staff_cost_rates = staff_cost_table[["Cargo", "valor_hora", "valor_fte"]].copy()

        staff_cost_table = staff_cost_table[["Cargo", "Quantidade", "custo_mes"]]

if not df_head.empty and head_time_col and head_role_col:
    head_proc = df_head.copy()
    head_proc[head_time_col] = coerce_datetime(head_proc[head_time_col])
    head_proc = head_proc.dropna(subset=[head_time_col])
    if head_qty_col and head_qty_col in head_proc.columns:
        head_proc[head_qty_col] = pd.to_numeric(head_proc[head_qty_col], errors="coerce").fillna(0)
    else:
        head_proc["Quantidade"] = 1
        head_qty_col = "Quantidade"

    head_role_slots = ensure_10min_grid(head_proc, head_time_col, head_qty_col, [head_role_col])
    head_total_slots = head_role_slots.groupby("slot_10", as_index=False)["qtd"].sum()

    if head_shift_col:
        head_shift_slots = ensure_10min_grid(head_proc, head_time_col, head_qty_col, [head_shift_col])

    head_role_slots["custo"] = 0.0
    if not df_custos.empty and cost_role_col and cost_per_hour_col:
        custos_map = df_custos[[cost_role_col, cost_per_hour_col]].copy()
        custos_map[cost_per_hour_col] = pd.to_numeric(custos_map[cost_per_hour_col], errors="coerce").fillna(0)
        head_role_slots = head_role_slots.merge(
            custos_map,
            left_on=head_role_col,
            right_on=cost_role_col,
            how="left",
        )
        head_role_slots["custo"] = head_role_slots["qtd"] * (head_role_slots[cost_per_hour_col].fillna(0) / 6.0)
    head_total_slots = head_role_slots.groupby("slot_10", as_index=False).agg({"qtd": "sum", "custo": "sum"})

    if not head_total_slots.empty:
        head_total_slots["dia"] = head_total_slots["slot_10"].dt.date
        peak_day_order = head_total_slots.groupby("dia")["qtd"].sum().sort_values(ascending=False)
        if not peak_day_order.empty:
            head_peak_day = peak_day_order.index[0]

    if not head_role_slots.empty:
        pass


col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Estimated Flights", "8.300")
col2.metric("Peak On Ground", "26")
col3.metric("Peak In Service", "24")
col4.metric("Average Estimated PNTs", "21")
col5.metric("Total Staff (Operational)", "1.036")


st.subheader(f"{tr('flight_chart')} — {tr('flight_peak_day')}: {flight_peak_day}" if flight_peak_day else tr("flight_chart"))

if flight_peak_day and not flight_detail.empty:
    selected_kind = "in_service"
    day_data = flight_detail[flight_detail["slot_10"].dt.date == flight_peak_day]
    day_data = day_data[day_data["kind"] == selected_kind]

    categories = sorted(day_data["category"].unique()) if not day_data.empty else []
    if categories:
        selected_categories = st.multiselect(tr("flight_category"), categories, default=categories)
        if not selected_categories:
            selected_categories = categories
    else:
        selected_categories = []

    chart_data = day_data[day_data["category"].isin(selected_categories)] if categories else day_data

    if not chart_data.empty:
        chart_data = chart_data[["slot_10", "category", "voos", "desc"]].copy()
        chart_data = expand_category_day(
            chart_data,
            "category",
            selected_categories if categories else sorted(chart_data["category"].unique()),
            flight_peak_day,
            value_cols=["voos"],
            text_cols=["desc"],
        )
        chart_data["kind"] = selected_kind
        hourly_data = aggregate_hourly_max(
            chart_data,
            "category",
            value_cols=["voos"],
            text_cols=["desc"],
        )
        hourly_data = hourly_data.sort_values("hour")
        total_curve = hourly_data.groupby("hour", as_index=False)["voos"].sum()

        base = alt.Chart(hourly_data)
        lines = base.mark_line(point=True).encode(
            x=alt.X("hour:T", axis=alt.Axis(format="%H:%M", tickCount=12, title=None)),
            y=alt.Y("voos:Q", title=tr("flight_slots")),
            color=alt.Color("category:N", title=tr("flight_category")),
            tooltip=[
                alt.Tooltip("hour:T", title=tr("tooltip_time"), format="%H:%M"),
                alt.Tooltip("category:N", title=tr("flight_category")),
                alt.Tooltip("voos:Q", title=tr("tooltip_qty"), format=".0f"),
                alt.Tooltip("desc:N", title=tr("tooltip_flights")),
            ],
        )

        total_line = alt.Chart(total_curve).mark_line(color="#333", strokeDash=[4, 4]).encode(
            x=alt.X("hour:T", axis=alt.Axis(format="%H:%M", title=None)),
            y=alt.Y("voos:Q", title=""),
            tooltip=[
                alt.Tooltip("hour:T", title=tr("tooltip_time"), format="%H:%M"),
                alt.Tooltip("voos:Q", title=tr("tooltip_qty"), format=".0f"),
            ],
        )

        total_text = total_line.mark_text(dy=-10, color="#333", fontWeight="bold").encode(
            text=alt.Text("voos:Q", format=".0f")
        )

        layers = [lines, total_line, total_text]
        if len(selected_categories) == 1:
            layers.append(
                alt.Chart(hourly_data)
                .mark_text(dy=-12)
                .encode(
                    x=alt.X("hour:T", axis=alt.Axis(format="%H:%M", title=None)),
                    y=alt.Y("voos:Q"),
                    text=alt.Text("voos:Q", format=".0f"),
                    color=alt.Color("category:N", legend=None),
                )
            )

        st.altair_chart(alt.layer(*layers).properties(height=280), use_container_width=True)
    else:
        st.warning(tr("flight_no_data"))
else:
    st.info(tr("missing_flights"))


st.subheader(f"{tr('people_chart')} — {head_peak_day}" if head_peak_day else tr("people_chart"))

if head_peak_day and not head_total_slots.empty:
    view_options = [tr("people_total"), tr("people_by_role")]
    people_view = st.radio(tr("people_selector"), view_options, index=0, horizontal=True)

    if people_view == tr("people_total"):
        total_day = head_total_slots[head_total_slots["slot_10"].dt.date == head_peak_day]
        if not total_day.empty:
            if "custo" not in total_day.columns:
                total_day["custo"] = 0.0
            total_day = align_day_dataframe(total_day[["slot_10", "qtd", "custo"]], ["qtd", "custo"], head_peak_day)
            total_day = total_day.sort_values("slot_10")
            base_total = alt.Chart(total_day).transform_window(
                rownum="row_number()",
                sort=[{"field": "slot_10"}]
            )
            line = base_total.mark_line(point=True, color="#1f77b4").encode(
                x=alt.X("slot_10:T", axis=alt.Axis(format="%H:%M", tickCount=12, title=None)),
                y=alt.Y("qtd:Q", title=tr("tooltip_qty")),
                tooltip=[
                    alt.Tooltip("slot_10:T", title=tr("tooltip_time"), format="%H:%M"),
                    alt.Tooltip("qtd:Q", title=tr("tooltip_qty"), format=".0f"),
                    alt.Tooltip("custo:Q", title=tr("tooltip_cost"), format=".0f"),
                ],
            )
            text = base_total.mark_text(dy=-10, fontWeight="bold").encode(
                x=alt.X("slot_10:T", axis=alt.Axis(format="%H:%M", title=None)),
                y=alt.Y("qtd:Q"),
                text=alt.condition(alt.datum.rownum % 3 == 1, alt.Text("qtd:Q", format=".0f"), alt.value("")),
            )
            st.altair_chart((line + text).properties(height=260), use_container_width=True)
        else:
            st.warning(tr("people_no_data"))
    else:
        role_day = head_role_slots[head_role_slots["slot_10"].dt.date == head_peak_day].copy()
        categories = sorted(role_day[head_role_col].unique()) if not role_day.empty else []
        if categories:
            selected_roles = st.multiselect(tr("people_category"), categories, default=categories)
            if not selected_roles:
                selected_roles = categories
        else:
            selected_roles = []

        if categories:
            role_day = role_day[role_day[head_role_col].isin(selected_roles)]

        if not role_day.empty:
            roles_for_expand = selected_roles if selected_roles else sorted(role_day[head_role_col].unique())
            if "custo" not in role_day.columns:
                role_day["custo"] = 0.0
            role_day = expand_category_day(
                role_day[["slot_10", head_role_col, "qtd", "custo"]],
                head_role_col,
                roles_for_expand,
                head_peak_day,
                value_cols=["qtd", "custo"],
            )
            role_day = role_day.sort_values(["slot_10", head_role_col])
            total_day = role_day.groupby("slot_10", as_index=False).agg(qtd=("qtd", "sum"))

            base = alt.Chart(role_day)
            lines = base.mark_line(point=True).encode(
                x=alt.X("slot_10:T", axis=alt.Axis(format="%H:%M", tickCount=12, title=None)),
                y=alt.Y("qtd:Q", title=tr("tooltip_qty")),
                color=alt.Color(f"{head_role_col}:N", title=tr("tooltip_role")),
                tooltip=[
                    alt.Tooltip("slot_10:T", title=tr("tooltip_time"), format="%H:%M"),
                    alt.Tooltip(f"{head_role_col}:N", title=tr("tooltip_role")),
                    alt.Tooltip("qtd:Q", title=tr("tooltip_qty"), format=".0f"),
                    alt.Tooltip("custo:Q", title=tr("tooltip_cost"), format=".0f"),
                ],
            )
            total_line = alt.Chart(total_day).mark_line(color="#333", strokeDash=[4, 4]).encode(
                x=alt.X("slot_10:T", axis=alt.Axis(format="%H:%M", title=None)),
                y=alt.Y("qtd:Q", title=""),
            )
            total_text = total_line.mark_text(dy=-10, fontWeight="bold").encode(text=alt.Text("qtd:Q", format=".0f"))

            role_layers = [lines, total_line, total_text]
            if len(selected_roles) == 1:
                text_layer = (
                    alt.Chart(role_day)
                    .transform_window(
                        rownum="row_number()",
                        groupby=[head_role_col],
                        sort=[{"field": "slot_10"}]
                    )
                    .mark_text(dy=-12)
                    .encode(
                        x=alt.X("slot_10:T", axis=alt.Axis(format="%H:%M", title=None)),
                        y=alt.Y("qtd:Q"),
                        text=alt.condition(alt.datum.rownum % 3 == 1, alt.Text("qtd:Q", format=".0f"), alt.value("")),
                        color=alt.Color(f"{head_role_col}:N", legend=None),
                    )
                )
                role_layers.append(text_layer)

            st.altair_chart(alt.layer(*role_layers).properties(height=280), use_container_width=True)
        else:
            st.warning(tr("people_no_data"))
else:
    st.info(tr("missing_head"))


st.subheader(tr("summary_flights"))

if not df_malha.empty and malha_time_col:
    flights_unique = df_malha.copy()
    flights_unique[malha_time_col] = coerce_datetime(flights_unique[malha_time_col])
    flights_unique = flights_unique.dropna(subset=[malha_time_col])
    flights_unique["dia"] = flights_unique[malha_time_col].dt.date
    dedup_cols = ["dia"]
    if malha_voo_col:
        dedup_cols.append(malha_voo_col)
    flights_unique = flights_unique.drop_duplicates(subset=dedup_cols)
    weekly_total = len(flights_unique)
    monthly_total = int(weekly_total * WEEKS_IN_MONTH)
    st.metric(tr("summary_flights_total"), f"{monthly_total:,.0f}")

    if malha_grupo_col and malha_grupo_col in flights_unique.columns:
        group_table = (
            flights_unique.groupby(malha_grupo_col)
            .size()
            .reset_index(name="semana")
            .assign(mes=lambda d: (d["semana"] * WEEKS_IN_MONTH).round())
        )
        group_table = format_table(group_table)
        st.markdown(f"**{tr('summary_group')}**")
        st.dataframe(group_table, use_container_width=True)

    if malha_tstpnt_col and malha_tstpnt_col in flights_unique.columns:
        tst_table = (
            flights_unique.groupby(malha_tstpnt_col)
            .size()
            .reset_index(name="semana")
            .assign(mes=lambda d: (d["semana"] * WEEKS_IN_MONTH).round())
        )
        tst_table = format_table(tst_table)
        st.markdown(f"**{tr('summary_tst')}**")
        st.dataframe(tst_table, use_container_width=True)
else:
    st.info(tr("missing_flights"))


st.subheader("Headcount Summary")

if not staff_people_table.empty:
    people_df = add_total_row(staff_people_table[["Cargo", "Quantidade"]], ["Quantidade"], "Cargo")
    staff_display = people_df.rename(columns={"Cargo": "Function", "Quantidade": "People"})
    staff_display = format_table(staff_display)
    st.markdown("**Staff Plan by Function**")
    st.dataframe(staff_display, use_container_width=True)

    if not staff_cost_table.empty:
        cost_df = add_total_row(staff_cost_table[["Cargo", "Quantidade", "custo_mes"]], ["Quantidade", "custo_mes"], "Cargo")
        cost_display = cost_df.rename(
            columns={
                "Cargo": "Function",
                "Quantidade": "People",
                "custo_mes": "Monthly Cost",
            }
        )
        cost_display = format_table(cost_display)
        cost_display = format_currency(cost_display, ["Monthly Cost"])
        st.dataframe(cost_display, use_container_width=True)

    if not staff_cost_rates.empty:
        rates_display = staff_cost_rates.rename(
            columns={
                "Cargo": "Function",
                "valor_hora": "Average Cost per Hour",
                "valor_fte": "Average Cost per FTE",
            }
        )
        rates_display = rates_display.fillna(0)
        rates_display = format_currency(rates_display, ["Average Cost per Hour", "Average Cost per FTE"], decimals=2)
        st.markdown("**Cost Rates by Function**")
        st.dataframe(rates_display, use_container_width=True)

if not head_total_slots.empty:
    hour_table = head_total_slots.copy()
    hour_table["hora"] = hour_table["slot_10"].dt.floor("H")
    hour_table = hour_table.sort_values(["hora", "qtd"], ascending=[True, False])
    hour_table = hour_table.groupby("hora", as_index=False).first()[["hora", "qtd", "custo"]]
    hour_table = hour_table.rename(columns={"hora": "Hour", "qtd": "People", "custo": "Cost"})
    hour_table = format_table(hour_table, time_columns=["Hour"])
    hour_table = format_currency(hour_table, ["Cost"])
    st.markdown("**Peak People per Hour**")
    st.dataframe(hour_table, use_container_width=True)
else:
    st.info("No headcount timeline data available.")


st.subheader("Cost Overview")

if not staff_cost_table.empty:
    metrics = {
        "Weekly Cost": f"R$ {total_staff_week_cost:,.0f}",
        "Monthly Cost": f"R$ {total_staff_month_cost:,.0f}",
        "Average Cost per Hour": f"R$ {avg_cost_hour:,.2f}",
        "Average Cost per FTE": f"R$ {weighted_fte_cost:,.0f}",
    }
    m_col1, m_col2, m_col3, m_col4 = st.columns(4)
    for col, (label, value) in zip([m_col1, m_col2, m_col3, m_col4], metrics.items()):
        col.metric(label, value)
else:
    st.info("Cost information unavailable.")
