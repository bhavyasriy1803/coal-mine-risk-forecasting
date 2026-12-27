import React from 'react';
import { useState, useEffect } from 'react';
import { fetchAPI } from '../api';
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid, Legend } from 'recharts';

const TT = { background: '#fff', border: '1px solid #e2e8f0', borderRadius: 6, fontSize: 12 };

const MODEL_LABELS = {
  decision_tree: 'Decision Tree',
  random_forest: 'Random Forest',
  logistic_regression: 'Logistic Regression',
  xgboost: 'XGBoost',
  lightgbm: 'LightGBM',
  voting_ensemble: 'Voting Ensemble',
};

const MODEL_COLORS = {
  decision_tree: '#94a3b8',
  random_forest: '#2563eb',
  logistic_regression: '#16a34a',
  xgboost: '#d97706',
  lightgbm: '#7c3aed',
  voting_ensemble: '#dc2626',
};

export default function ModelPerformance() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchAPI('/models/performance').then(setData).catch(console.error).finally(() => setLoading(false));
  }, []);

  if (loading) return <div className="loading"><div className="loading-spinner"></div>Loading model metrics...</div>;
  if (!data) return <div className="loading">Failed to load model performance data</div>;

  const { models } = data;
  const modelNames = Object.keys(models);

  const metrics = ['accuracy', 'f1_macro', 'recall_macro', 'precision_macro', 'roc_auc_macro'];
  const barData = metrics.map(m => {
    const row = { metric: m.replace(/_/g, ' ').replace('macro', '').trim() };
    modelNames.forEach(name => { row[name] = models[name][m] || 0; });
    return row;
  });

  const bestModel = modelNames.reduce((best, name) =>
    (models[name].f1_macro || 0) > (models[best]?.f1_macro || 0) ? name : best, modelNames[0]);

  return (
    <div>
      <div className="page-header">
        <h2>Model Evaluation</h2>
        <p>Comparison of classification models — Temporal validation (Train: 2003–2020, Test: 2021–2024)</p>
      </div>

      {/* Model Summary Cards */}
      <div className="stats-grid">
        {modelNames.map(name => (
          <div key={name} className={`stat-card ${name === bestModel ? 'green' : 'blue'}`}>
            <div className="stat-label">{MODEL_LABELS[name] || name} {name === bestModel && '(Best)'}</div>
            <div className="stat-value">{((models[name].accuracy || 0) * 100).toFixed(1)}%</div>
            <div className="stat-sub">
              F1: {((models[name].f1_macro || 0) * 100).toFixed(1)}% · AUC: {((models[name].roc_auc_macro || 0) * 100).toFixed(1)}%
            </div>
          </div>
        ))}
      </div>

      <div className="charts-grid">
        {/* Comparison Chart */}
        <div className="chart-card full-width">
          <div className="card-header"><div className="card-title">Model Comparison</div></div>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={barData} layout="vertical">
              <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
              <XAxis type="number" stroke="#94a3b8" fontSize={11} domain={[0, 1]} tickFormatter={v => `${(v*100).toFixed(0)}%`} />
              <YAxis type="category" dataKey="metric" stroke="#94a3b8" fontSize={11} width={100} />
              <Tooltip contentStyle={TT} formatter={v => `${(v*100).toFixed(1)}%`} />
              <Legend />
              {modelNames.map(name => (
                <Bar key={name} dataKey={name} name={MODEL_LABELS[name]} fill={MODEL_COLORS[name]} radius={[0, 3, 3, 0]} />
              ))}
            </BarChart>
          </ResponsiveContainer>
        </div>

        {/* Confusion Matrices */}
        {modelNames.map(name => {
          const cm = models[name].confusion_matrix;
          if (!cm) return null;
          const labels = ['Low', 'Med', 'High'];
          const maxVal = Math.max(...cm.flat());
          return (
            <div key={name} className="chart-card">
              <div className="card-header"><div className="card-title">{MODEL_LABELS[name]} — Confusion Matrix</div></div>
              <div className="confusion-matrix" style={{ margin: '12px auto' }}>
                <div className="cm-header"></div>
                {labels.map(l => <div key={l} className="cm-header" style={{ fontWeight: 600 }}>{l}</div>)}
                {cm.map((row, i) => (
                  <React.Fragment key={`row-${i}`}>
                    <div className="cm-header" style={{ fontWeight: 600, textAlign: 'right' }}>{labels[i]}</div>
                    {row.map((val, j) => {
                      const intensity = val / maxVal;
                      const isCorrect = i === j;
                      const bg = isCorrect
                        ? `rgba(22, 163, 74, ${0.08 + intensity * 0.35})`
                        : `rgba(220, 38, 38, ${intensity * 0.2})`;
                      return (
                        <div key={`${i}-${j}`} className="cm-cell" style={{ background: bg, color: '#1e293b' }}>
                          {val}
                        </div>
                      );
                    })}
                  </React.Fragment>
                ))}
              </div>
              <div style={{ textAlign: 'center', fontSize: 11, color: '#94a3b8', marginTop: 6 }}>
                Rows: Actual · Columns: Predicted
              </div>
            </div>
          );
        })}
      </div>

      {/* Per-Class Metrics Table */}
      <div className="card">
        <div className="card-header"><div className="card-title">Per-Class Performance Metrics</div></div>

        <table className="data-table">
          <thead>
            <tr>
              <th rowSpan={2}>Model</th>
              <th rowSpan={2}>Accuracy</th>
              <th rowSpan={2}>Macro F1</th>
              <th rowSpan={2}>ROC-AUC</th>
              <th colSpan={3} style={{ textAlign: 'center', borderBottom: '2px solid #16a34a' }}>Low Risk</th>
              <th colSpan={3} style={{ textAlign: 'center', borderBottom: '2px solid #d97706' }}>Medium Risk</th>
              <th colSpan={3} style={{ textAlign: 'center', borderBottom: '2px solid #dc2626' }}>High Risk</th>
            </tr>
            <tr>
              <th>Prec</th><th>Recall</th><th>F1</th>
              <th>Prec</th><th>Recall</th><th>F1</th>
              <th>Prec</th><th>Recall</th><th>F1</th>
            </tr>
          </thead>
          <tbody>
            {modelNames.map(name => {
              const m = models[name];
              const fmt = v => ((v || 0) * 100).toFixed(1) + '%';
              return (
                <tr key={name} style={{ background: name === bestModel ? '#f0fdf4' : 'transparent' }}>
                  <td style={{ fontWeight: 600, color: MODEL_COLORS[name] || '#475569' }}>
                    {MODEL_LABELS[name] || name} {name === bestModel && '★'}
                  </td>
                  <td>{fmt(m.accuracy)}</td>
                  <td>{fmt(m.f1_macro)}</td>
                  <td>{fmt(m.roc_auc_macro)}</td>
                  <td>{fmt(m.precision_Low)}</td>
                  <td>{fmt(m.recall_Low)}</td>
                  <td>{fmt(m.f1_Low)}</td>
                  <td>{fmt(m.precision_Medium)}</td>
                  <td>{fmt(m.recall_Medium)}</td>
                  <td>{fmt(m.f1_Medium)}</td>
                  <td style={{ fontWeight: 600 }}>{fmt(m.precision_High)}</td>
                  <td style={{ fontWeight: 600 }}>{fmt(m.recall_High)}</td>
                  <td style={{ fontWeight: 600 }}>{fmt(m.f1_High)}</td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </div>
  );
}
