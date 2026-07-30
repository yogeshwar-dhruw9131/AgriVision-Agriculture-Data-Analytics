"""Interactive Plotly dashboard for AgriVision."""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

try:
    from .analysis import calculate_kpis
    from .data_cleaning import load_and_clean_data
except ImportError:  # pragma: no cover - fallback for direct script execution
    from analysis import calculate_kpis
    from data_cleaning import load_and_clean_data

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUTS_DIR = PROJECT_ROOT / "outputs"
OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
DASHBOARD_PATH = OUTPUTS_DIR / "agri_dashboard.html"


def build_dashboard(df: pd.DataFrame | None = None) -> None:
    """Create a polished, interactive agriculture dashboard and save it as HTML."""
    data = df if df is not None else load_and_clean_data()

    states = ["All", *sorted(data["State"].astype(str).unique())]
    crops = ["All", *sorted(data["Crop"].astype(str).unique())]
    years = ["All", *sorted(data["Year"].astype(int).unique())]

    html_template = """<!DOCTYPE html>
<html lang=\"en\">
<head>
  <meta charset=\"utf-8\" />
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\" />
  <title>AgriVision Dashboard</title>
  <script src=\"https://cdn.plot.ly/plotly-2.35.2.min.js\"></script>
  <style>
    :root {
      --green-900: #1b5e20;
      --green-700: #2e7d32;
      --green-500: #66bb6a;
      --green-100: #e8f5e9;
      --gray-100: #f7f9f7;
      --gray-300: #d8e2da;
      --text-900: #1f2937;
      --text-700: #475569;
      --white: #ffffff;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: 'Segoe UI', Arial, sans-serif;
      background: linear-gradient(135deg, #f4fbf2 0%, #edf7ee 100%);
      color: var(--text-900);
    }
    .dashboard-shell { max-width: 1500px; margin: 0 auto; padding: 24px; }
    .topbar { display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap; margin-bottom: 18px; }
    .title-block h1 { margin: 0 0 6px; font-size: 30px; color: var(--green-900); font-weight: 700; }
    .title-block p { margin: 0; color: var(--text-700); font-size: 14px; }
    .filters { display: flex; gap: 12px; flex-wrap: wrap; align-items: center; background: rgba(255,255,255,0.85); padding: 12px 14px; border-radius: 14px; box-shadow: 0 8px 24px rgba(27, 94, 32, 0.08); backdrop-filter: blur(6px); }
    .filter-group { display: flex; flex-direction: column; gap: 4px; min-width: 140px; }
    .filter-group label { font-size: 12px; font-weight: 600; color: var(--green-700); text-transform: uppercase; letter-spacing: 0.5px; }
    select { border: 1px solid var(--gray-300); border-radius: 10px; padding: 8px 10px; font-size: 13px; color: var(--text-900); background: var(--white); outline: none; }
    .kpi-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 14px; margin-bottom: 16px; }
    .kpi-card { background: var(--white); border-radius: 18px; padding: 16px 18px; box-shadow: 0 10px 24px rgba(27, 94, 32, 0.08); border: 1px solid rgba(102, 187, 106, 0.14); min-height: 120px; display: flex; flex-direction: column; justify-content: center; transition: transform 0.2s ease, box-shadow 0.2s ease; }
    .kpi-card:hover { transform: translateY(-2px); box-shadow: 0 14px 28px rgba(27, 94, 32, 0.12); }
    .kpi-card .card-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; }
    .kpi-card .icon { font-size: 24px; background: var(--green-100); width: 42px; height: 42px; display: grid; place-items: center; border-radius: 12px; }
    .kpi-card .title { font-size: 13px; font-weight: 600; color: var(--text-700); }
    .kpi-card .value { font-size: 22px; font-weight: 700; color: var(--green-900); line-height: 1.2; word-break: break-word; }
    .kpi-card.text-only .value { font-size: 17px; color: var(--green-700); line-height: 1.3; }
    .chart-grid { display: grid; grid-template-columns: repeat(3, minmax(320px, 1fr)); gap: 14px; }
    .chart-card { background: var(--white); border-radius: 18px; padding: 14px; box-shadow: 0 10px 24px rgba(27, 94, 32, 0.08); border: 1px solid rgba(102, 187, 106, 0.14); min-height: 360px; }
    .chart-card h3 { margin: 2px 0 10px; font-size: 16px; color: var(--green-900); }
    .plot-container { height: 300px; width: 100%; }
    .footer { text-align: center; font-size: 13px; color: var(--text-700); margin-top: 18px; padding-bottom: 8px; }
    @media (max-width: 1100px) { .kpi-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } .chart-grid { grid-template-columns: 1fr; } }
    @media (max-width: 720px) { .dashboard-shell { padding: 14px; } .kpi-grid { grid-template-columns: 1fr; } .topbar { align-items: flex-start; } .filters { width: 100%; } }
  </style>
</head>
<body>
  <div class=\"dashboard-shell\">
    <div class=\"topbar\">
      <div class=\"title-block\">
        <h1>AgriVision Dashboard</h1>
        <p>Smart crop production analytics with professional business insights</p>
      </div>
      <div class=\"filters\">
        <div class=\"filter-group\">
          <label for=\"stateFilter\">State</label>
          <select id=\"stateFilter\"></select>
        </div>
        <div class=\"filter-group\">
          <label for=\"cropFilter\">Crop</label>
          <select id=\"cropFilter\"></select>
        </div>
        <div class=\"filter-group\">
          <label for=\"yearFilter\">Year</label>
          <select id=\"yearFilter\"></select>
        </div>
      </div>
    </div>
    <div class=\"kpi-grid\" id=\"kpiGrid\"></div>
    <div class=\"chart-grid\">
      <div class=\"chart-card\"><h3>Yearly Production Trend</h3><div class=\"plot-container\" id=\"productionChart\"></div></div>
      <div class=\"chart-card\"><h3>Crop Analysis</h3><div class=\"plot-container\" id=\"cropChart\"></div></div>
      <div class=\"chart-card\"><h3>State Analysis</h3><div class=\"plot-container\" id=\"stateChart\"></div></div>
    </div>
    <div class=\"footer\">Developed by Yogeshwar Dhruw</div>
  </div>
  <script id=\"dataset\" type=\"application/json\">{dataset_json}</script>
  <script>
    const dataset = JSON.parse(document.getElementById('dataset').textContent);
    const stateSelect = document.getElementById('stateFilter');
    const cropSelect = document.getElementById('cropFilter');
    const yearSelect = document.getElementById('yearFilter');
    const kpiGrid = document.getElementById('kpiGrid');

    const stateValues = ['All', ...new Set(dataset.map(item => item.State))].sort();
    const cropValues = ['All', ...new Set(dataset.map(item => item.Crop))].sort();
    const yearValues = ['All', ...new Set(dataset.map(item => item.Year))].sort((a, b) => a - b);

    function populateSelect(select, values) {
      select.innerHTML = values.map(value => `<option value=\"${value}\">${value}</option>`).join('');
    }
    populateSelect(stateSelect, stateValues);
    populateSelect(cropSelect, cropValues);
    populateSelect(yearSelect, yearValues);

    function filterData() {
      const state = stateSelect.value;
      const crop = cropSelect.value;
      const year = yearSelect.value;
      return dataset.filter(item => {
        const matchesState = state === 'All' || item.State === state;
        const matchesCrop = crop === 'All' || item.Crop === crop;
        const matchesYear = year === 'All' || String(item.Year) === String(year);
        return matchesState && matchesCrop && matchesYear;
      });
    }

    function sum(values) {
      return values.reduce((acc, value) => acc + value, 0);
    }

    function buildMetrics(filtered) {
      const totalProduction = sum(filtered.map(item => Number(item.Production_Ton || 0)));
      const totalArea = sum(filtered.map(item => Number(item.Area_Hectare || 0)));
      const averageYield = filtered.length ? (sum(filtered.map(item => Number(item.Yield_Ton_Per_Hectare || 0))) / filtered.length) : 0;
      const averageRainfall = filtered.length ? (sum(filtered.map(item => Number(item.Rainfall_mm || 0))) / filtered.length) : 0;
      const totalProfit = sum(filtered.map(item => Number(item.Profit || 0)));

      const cropTotals = filtered.reduce((acc, item) => {
        acc[item.Crop] = (acc[item.Crop] || 0) + Number(item.Production_Ton || 0);
        return acc;
      }, {});
      const highestCrop = Object.entries(cropTotals).sort((a, b) => b[1] - a[1])[0]?.[0] || 'N/A';

      const stateTotals = filtered.reduce((acc, item) => {
        acc[item.State] = (acc[item.State] || 0) + Number(item.Production_Ton || 0);
        return acc;
      }, {});
      const highestState = Object.entries(stateTotals).sort((a, b) => b[1] - a[1])[0]?.[0] || 'N/A';

      const seasonYield = filtered.reduce((acc, item) => {
        acc[item.Season] = acc[item.Season] || { total: 0, count: 0 };
        acc[item.Season].total += Number(item.Yield_Ton_Per_Hectare || 0);
        acc[item.Season].count += 1;
        return acc;
      }, {});
      const bestSeason = Object.entries(seasonYield)
        .map(([season, values]) => ({ season, avg: values.total / values.count }))
        .sort((a, b) => b.avg - a.avg)[0]?.season || 'N/A';

      return { totalProduction, totalArea, averageYield, averageRainfall, totalProfit, highestCrop, highestState, bestSeason };
    }

    function renderKpis(metrics) {
      const cards = [
        { title: 'Total Production', value: `${metrics.totalProduction.toLocaleString(undefined, {maximumFractionDigits: 0})} tons`, icon: '🌾', textOnly: false },
        { title: 'Total Area', value: `${metrics.totalArea.toLocaleString(undefined, {maximumFractionDigits: 0})} ha`, icon: '🧺', textOnly: false },
        { title: 'Average Yield', value: `${metrics.averageYield.toFixed(3)} ton/ha`, icon: '📈', textOnly: false },
        { title: 'Average Rainfall', value: `${metrics.averageRainfall.toFixed(2)} mm`, icon: '💧', textOnly: false },
        { title: 'Total Profit', value: `₹${metrics.totalProfit.toLocaleString(undefined, {maximumFractionDigits: 0})}`, icon: '💰', textOnly: false },
        { title: 'Highest Crop', value: metrics.highestCrop, icon: '🌽', textOnly: true },
        { title: 'Highest State', value: metrics.highestState, icon: '🗺️', textOnly: true },
        { title: 'Best Season', value: metrics.bestSeason, icon: '☀️', textOnly: true }
      ];

      kpiGrid.innerHTML = cards.map(card => `
        <div class=\"kpi-card ${card.textOnly ? 'text-only' : ''}\">
          <div class=\"card-top\">
            <div class=\"title\">${card.title}</div>
            <div class=\"icon\">${card.icon}</div>
          </div>
          <div class=\"value\">${card.value}</div>
        </div>
      `).join('');
    }

    function makeChartLayout(title) {
      return {
        margin: { l: 20, r: 20, t: 36, b: 10 },
        paper_bgcolor: 'rgba(0,0,0,0)',
        plot_bgcolor: 'rgba(0,0,0,0)',
        font: { family: 'Segoe UI', size: 12, color: '#1f2937' },
        hovermode: 'x unified',
        showlegend: false,
        title: { text: title, x: 0.5, xanchor: 'center', font: { size: 16, color: '#1b5e20', family: 'Segoe UI' } }
      };
    }

    function drawCharts(filtered) {
      const yearly = filtered.reduce((acc, item) => {
        acc[item.Year] = (acc[item.Year] || 0) + Number(item.Production_Ton || 0);
        return acc;
      }, {});
      const yearlyData = Object.entries(yearly).sort((a, b) => Number(a[0]) - Number(b[0]));
      const productionTrace = {
        x: yearlyData.map(([year]) => year),
        y: yearlyData.map(([, value]) => value),
        type: 'scatter',
        mode: 'lines+markers',
        line: { color: '#2e7d32', width: 3 },
        marker: { color: '#66bb6a', size: 7 },
        fill: 'tozeroy',
        fillcolor: 'rgba(102, 187, 106, 0.18)'
      };
      Plotly.newPlot('productionChart', [productionTrace], makeChartLayout('Yearly Production Trend'), { responsive: true });

      const cropTotals = filtered.reduce((acc, item) => {
        acc[item.Crop] = (acc[item.Crop] || 0) + Number(item.Production_Ton || 0);
        return acc;
      }, {});
      const cropEntries = Object.entries(cropTotals).sort((a, b) => b[1] - a[1]);
      const cropTrace = {
        x: cropEntries.map(([crop]) => crop),
        y: cropEntries.map(([, value]) => value),
        type: 'bar',
        marker: { color: ['#2e7d32', '#66bb6a', '#7cb342', '#a5d6a7', '#c8e6c9', '#e8f5e9'].slice(0, cropEntries.length) }
      };
      Plotly.newPlot('cropChart', [cropTrace], makeChartLayout('Crop Analysis'), { responsive: true });

      const stateTotals = filtered.reduce((acc, item) => {
        acc[item.State] = (acc[item.State] || 0) + Number(item.Production_Ton || 0);
        return acc;
      }, {});
      const stateEntries = Object.entries(stateTotals).sort((a, b) => b[1] - a[1]);
      const stateTrace = {
        x: stateEntries.map(([state]) => state),
        y: stateEntries.map(([, value]) => value),
        type: 'bar',
        marker: { color: ['#1b5e20', '#2e7d32', '#66bb6a', '#81c784', '#a5d6a7'].slice(0, stateEntries.length) }
      };
      Plotly.newPlot('stateChart', [stateTrace], makeChartLayout('State Analysis'), { responsive: true });
    }

    function updateDashboard() {
      const filtered = filterData();
      const metrics = buildMetrics(filtered);
      renderKpis(metrics);
      drawCharts(filtered);
    }

    [stateSelect, cropSelect, yearSelect].forEach(select => select.addEventListener('change', updateDashboard));
    updateDashboard();
  </script>
</body>
</html>
"""

    dataset_json = data.to_json(orient="records")
    html_output = html_template.replace("{dataset_json}", dataset_json)
    DASHBOARD_PATH.write_text(html_output, encoding="utf-8")


if __name__ == "__main__":
    build_dashboard()
    print(f"Dashboard saved to {DASHBOARD_PATH}")
