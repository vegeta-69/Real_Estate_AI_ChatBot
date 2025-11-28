from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .query_parser import QueryParser
from .data_handler import DataHandler
import random

class AnalyzeQueryView(APIView):
    def post(self, request):
        query = request.data.get('query', '')
        if not query:
            return Response({"error": "Query is empty"}, status=status.HTTP_400_BAD_REQUEST)

        parser = QueryParser()
        parsed = parser.parse(query)
        
        mode = parsed['mode']
        areas = parsed['areas']
        
        data_handler = DataHandler.get_instance()
        
        response_data = {
            "mode": mode,
            "areas": areas,
            "summary": "",
            "chart": {},
            "table": {},
            "meta": {
                "error": None
            }
        }

        if not areas:
            available_areas = data_handler.get_all_areas()
            suggestions = ", ".join(available_areas[:5]) + "..."
            response_data['meta']['error'] = f"I couldn't detect any valid locality from your query. Try one of these: {suggestions}"
            response_data['summary'] = f"Available localities: {', '.join(available_areas)}"
            return Response(response_data)

        # Generate Data based on Mode
        if mode == "single":
            area = areas[0]
            price_trend = data_handler.get_price_trend(area)
            demand_trend = data_handler.get_demand_trend(area)
            
            # Chart Data
            response_data['chart'] = {
                "type": "line",
                "xLabel": "Year",
                "yLabel": "Value",
                "series": [
                    {
                        "label": f"{area} Price",
                        "data": [{"year": d['year'], "value": d['price']} for d in price_trend],
                        "color": "#8884d8"
                    },
                    {
                        "label": f"{area} Demand",
                        "data": [{"year": d['year'], "value": d['demand']} for d in demand_trend],
                        "color": "#82ca9d"
                    }
                ]
            }
            
            # Table Data
            df_area = data_handler.filter_by_area(area)
            response_data['table'] = {
                "columns": list(df_area.columns),
                "rows": df_area.to_dict('records')
            }
            
            # Summary
            latest = df_area.sort_values('year').iloc[-1]
            response_data['summary'] = f"Analysis for {area}: In {latest['year']}, the average price was {latest['price']} with a demand index of {latest['demand']}. The trend shows market activity over the recorded years."

        elif mode == "compare":
            # Compare multiple areas (or just 2)
            # We will show Demand Trend for comparison as per requirements example, or Price. 
            # Let's show Price for now or both if possible. The requirement says "demand trend of each locality".
            
            response_data['chart'] = {
                "type": "line",
                "xLabel": "Year",
                "yLabel": "Demand",
                "series": []
            }
            
            colors = ["#8884d8", "#82ca9d", "#ffc658", "#ff7300"]
            
            summary_parts = []
            
            all_rows = []
            
            for i, area in enumerate(areas):
                demand_trend = data_handler.get_demand_trend(area)
                response_data['chart']['series'].append({
                    "label": f"{area} Demand",
                    "data": [{"year": d['year'], "value": d['demand']} for d in demand_trend],
                    "color": colors[i % len(colors)]
                })
                
                df_area = data_handler.filter_by_area(area)
                all_rows.extend(df_area.to_dict('records'))
                
                latest = df_area.sort_values('year').iloc[-1]
                summary_parts.append(f"{area} (Demand: {latest['demand']})")

            response_data['table'] = {
                "columns": ["year", "area", "price", "demand", "size"], # Hardcoded or dynamic
                "rows": all_rows
            }
            
            response_data['summary'] = f"Comparison: {' vs '.join(areas)}. Latest demand figures: {', '.join(summary_parts)}."

        elif mode == "growth":
            # Price growth for area
            area = areas[0]
            growth_data = data_handler.get_growth(area)
            
            if growth_data:
                response_data['meta']['price_growth_percent'] = growth_data['growth_percent']
                
                price_trend = data_handler.get_price_trend(area)
                response_data['chart'] = {
                    "type": "line",
                    "xLabel": "Year",
                    "yLabel": "Price",
                    "series": [
                        {
                            "label": f"{area} Price",
                            "data": [{"year": d['year'], "value": d['price']} for d in price_trend],
                            "color": "#8884d8"
                        }
                    ]
                }
                
                df_area = data_handler.filter_by_area(area)
                response_data['table'] = {
                    "columns": list(df_area.columns),
                    "rows": df_area.to_dict('records')
                }
                
                response_data['summary'] = f"{area} has seen a price growth of {growth_data['growth_percent']}% from {growth_data['start_year']} to {growth_data['end_year']}."
            else:
                response_data['meta']['error'] = "Insufficient data to calculate growth."
                response_data['summary'] = "Not enough data points to calculate growth."

        return Response(response_data)
