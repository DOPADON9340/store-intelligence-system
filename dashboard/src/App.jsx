import { useEffect, useState } from "react";
import axios from "axios";
import OccupancyChart from "./components/OccupancyChart";
import "./App.css";
 
const API_BASE_URL =
  "https://store-intelligence-system-zpww.onrender.com";
 
function App() {
  const [dashboardData, setDashboardData] = useState({
    metrics: { entries: 0, exits: 0, occupancy: 0 },
    queueCount: 0,
    avgDwellTime: 0,
    alerts: [],
    chartData: [],
  });
  const [isLoading, setIsLoading] = useState(true);
  const [hasError, setHasError] = useState(false);
 
  useEffect(() => {
    loadData();
    const interval = setInterval(loadData, 3000);
    return () => clearInterval(interval);
  }, []);
 
  async function loadData() {
    try {
      const [metricsRes, queueRes, dwellRes, alertsRes, historyRes] =
        await Promise.all([
          axios.get(`${API_BASE_URL}/metrics`),
          axios.get(`${API_BASE_URL}/queue`),
          axios.get(`${API_BASE_URL}/avg-dwell-time`),
          axios.get(`${API_BASE_URL}/alerts`),
          axios.get(`${API_BASE_URL}/occupancy-history`),
        ]);
 
      setDashboardData({
        metrics: metricsRes.data,
        queueCount: queueRes.data.queue_count,
        avgDwellTime: dwellRes.data.avg_dwell_time,
        alerts: alertsRes.data,
        chartData: historyRes.data,
      });
      setHasError(false);
    } catch (error) {
      console.error("Dashboard Sync Error:", error);
      setHasError(true);
    } finally {
      setIsLoading(false);
    }
  }
 
  const { metrics, queueCount, avgDwellTime, alerts, chartData } = dashboardData;
 
  return (
    <div className="dashboard">
      {/* Header */}
      <header className="dashboard-header">
        <h1 className="dashboard-title">Store Intelligence</h1>
        <div className="status-indicators">
          {isLoading && <span className="sync-indicator">Syncing</span>}
          {hasError && <span className="error-indicator">Connection Lost</span>}
        </div>
      </header>
 
      {/* Metrics */}
      <div className="metrics-grid">
        <div className="card highlight">
          <h3>Current Occupancy</h3>
          <h1>{metrics.occupancy}</h1>
        </div>
        <div className="card">
          <h3>Total Entries</h3>
          <h1>{metrics.entries}</h1>
        </div>
        <div className="card">
          <h3>Total Exits</h3>
          <h1>{metrics.exits}</h1>
        </div>
        <div className="card">
          <h3>Queue Count</h3>
          <h1>{queueCount}</h1>
        </div>
        <div className="card">
          <h3>Avg Dwell Time</h3>
          <h1>{Math.round(avgDwellTime)}<span style={{ fontSize: "1rem", color: "var(--text-muted)", marginLeft: "4px" }}>s</span></h1>
        </div>
      </div>
 
      {/* Chart */}
      <div className="chart-container">
        <OccupancyChart data={chartData} />
      </div>
 
      {/* Heatmap */}
      <div className="heatmap-section">
        <h2 className="heatmap-title">Heatmap Analytics</h2>
        <img src="/heatmap.png" alt="Store Heatmap" className="heatmap-image" />
      </div>
 
      {/* Alerts */}
      <div className="alert-section">
        <h2 className="alert-title">Live Alerts</h2>
        {alerts.length === 0 ? (
          <div className="no-alert">All systems nominal — no active alerts</div>
        ) : (
          <div className="alert-list">
            {alerts.map((alert, index) => (
              <div
                key={alert.id || index}
                className={`alert-card ${alert.level || "info"}`}
              >
                <span className="alert-time">{alert.timestamp || "Live"}</span>
                <p className="alert-msg">{alert.message}</p>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
 
export default App;