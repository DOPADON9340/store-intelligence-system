import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip
} from "recharts";

function OccupancyChart({ data }) {

  return (
    <div>

      <h2>
        Occupancy Trend
      </h2>

      <LineChart
        width={900}
        height={350}
        data={data}
      >

        <CartesianGrid strokeDasharray="3 3" />

        <XAxis dataKey="time" />

        <YAxis />

        <Tooltip />

        <Line
          type="monotone"
          dataKey="occupancy"
          stroke="#8884d8"
          strokeWidth={3}
        />

      </LineChart>

    </div>
  );
}

export default OccupancyChart;