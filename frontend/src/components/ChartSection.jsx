import React from 'react';
import { Card } from 'react-bootstrap';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

const CustomTooltip = ({ active, payload, label }) => {
    if (active && payload && payload.length) {
        return (
            <div className="bg-white p-3 shadow-sm rounded border border-light">
                <p className="mb-2 fw-bold text-dark">{label}</p>
                {payload.map((entry, index) => (
                    <p key={index} className="mb-0" style={{ color: entry.color }}>
                        {entry.name}: <span className="fw-bold">{entry.value}</span>
                    </p>
                ))}
            </div>
        );
    }
    return null;
};

const ChartSection = ({ chartData }) => {
    if (!chartData || !chartData.series) return null;

    const { xLabel, yLabel, series } = chartData;

    const allYears = new Set();
    series.forEach(s => {
        s.data.forEach(d => allYears.add(d.year));
    });
    const years = Array.from(allYears).sort();

    const data = years.map(year => {
        const obj = { name: year };
        series.forEach(s => {
            const point = s.data.find(d => d.year === year);
            if (point) {
                obj[s.label] = point.value;
            }
        });
        return obj;
    });

    return (
        <Card className="mb-4 border-0">
            <Card.Body className="p-3 p-md-4">
                <h5 className="card-title mb-4 fw-bold text-primary">Trend Analysis</h5>
                <div style={{ width: '100%', height: 300, minHeight: '300px' }} className="chart-container">
                    <ResponsiveContainer>
                        <LineChart data={data} margin={{ top: 5, right: 10, left: -10, bottom: 5 }}>
                            <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#E5E7EB" />
                            <XAxis
                                dataKey="name"
                                axisLine={false}
                                tickLine={false}
                                tick={{ fill: '#6B7280', fontSize: 12 }}
                                dy={10}
                            />
                            <YAxis
                                axisLine={false}
                                tickLine={false}
                                tick={{ fill: '#6B7280', fontSize: 12 }}
                            />
                            <Tooltip content={<CustomTooltip />} />
                            <Legend wrapperStyle={{ paddingTop: '20px' }} />
                            {series.map((s, index) => (
                                <Line
                                    key={s.label}
                                    type="monotone"
                                    dataKey={s.label}
                                    stroke={s.color || "#4F46E5"}
                                    strokeWidth={3}
                                    dot={{ r: 4, strokeWidth: 2, fill: '#fff' }}
                                    activeDot={{ r: 6, strokeWidth: 0 }}
                                />
                            ))}
                        </LineChart>
                    </ResponsiveContainer>
                </div>
            </Card.Body>
        </Card>
    );
};

export default ChartSection;
