import re
from .data_handler import DataHandler

class QueryParser:
    def __init__(self):
        self.data_handler = DataHandler.get_instance()
        self.all_areas = self.data_handler.get_all_areas()

    def parse(self, query_text):
        # Clean query: remove punctuation (except maybe hyphens in names?) and extra spaces
        # For simplicity, let's just replace common punctuation with spaces
        clean_query = re.sub(r'[^\w\s]', ' ', query_text).lower()
        clean_query = " " + clean_query + " " # Pad with spaces for word boundary checks if needed
        
        # Detect areas
        found_areas = []
        # Sort areas by length descending to match longer names first
        sorted_areas = sorted(self.all_areas, key=len, reverse=True)
        
        for area in sorted_areas:
            # Check for exact word match or substring if distinct enough
            # Simple substring check is usually fine for these names
            if area.lower() in clean_query:
                found_areas.append(area)
        
        # Deduplicate while preserving order
        found_areas = list(dict.fromkeys(found_areas))

        # Detect Mode
        mode = "single"
        
        if "compare" in clean_query or " vs " in clean_query or "versus" in clean_query:
            mode = "compare"
        elif len(found_areas) > 1:
            # Implicit comparison if multiple areas mentioned
            mode = "compare"
        elif "growth" in clean_query or ("price" in clean_query and "trend" in clean_query and "last" in clean_query):
             # Heuristic for growth: "growth" keyword OR "price trend last X years"
             # But requirement says: "words like 'price' and 'growth' or 'trend' and a phrase like 'last' and a number"
             if "growth" in clean_query:
                 mode = "growth"
             elif "price" in clean_query and ("trend" in clean_query or "increase" in clean_query) and "last" in clean_query:
                 mode = "growth"

        # Default to single if only 1 area and no other strong signals
        if mode == "compare" and len(found_areas) == 1:
            # User asked to compare but only gave one area? 
            # Fallback to single or maybe keep compare and ask for another?
            # Requirement: "If exactly one area is detected: treat it as a single locality analysis."
            mode = "single"

        return {
            "mode": mode,
            "areas": found_areas,
            "original_query": query_text
        }
