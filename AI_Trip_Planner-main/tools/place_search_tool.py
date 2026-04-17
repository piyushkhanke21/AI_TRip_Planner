import os
from utils.place_info_search import GooglePlaceSearchTool, TavilyPlaceSearchTool
from typing import List
from langchain.tools import tool
from dotenv import load_dotenv

class PlaceSearchTool:
    def __init__(self):
        load_dotenv()
        self.google_api_key = os.environ.get("GPLACES_API_KEY", "").strip()
        self.tavily_api_key = os.environ.get("TAVILY_API_KEY", "").strip()
        self.google_places_search = (
            GooglePlaceSearchTool(self.google_api_key) if self.google_api_key else None
        )
        self.tavily_search = TavilyPlaceSearchTool()
        self.place_search_tool_list = self._setup_tools()

    def _search_place(self, place: str, google_method: str, tavily_method: str, label: str) -> str:
        if self.google_places_search:
            try:
                result = getattr(self.google_places_search, google_method)(place)
                if result:
                    return f"Following are the {label} of {place} as suggested by Google: {result}"
            except Exception as e:
                google_error = str(e)
            else:
                google_error = "Google Places returned no results."
        else:
            google_error = "GPLACES_API_KEY is not configured."

        if self.tavily_api_key:
            try:
                result = getattr(self.tavily_search, tavily_method)(place)
                return (
                    f"Google Places is unavailable because {google_error}\n"
                    f"Following are the {label} of {place}: {result}"
                )
            except Exception as e:
                return (
                    f"Could not search {label} for {place}. "
                    f"Google Places issue: {google_error}. Tavily issue: {e}"
                )

        return (
            f"Place search is not configured. Add GPLACES_API_KEY or TAVILY_API_KEY "
            f"to .env to search {label} for {place}."
        )

    def _setup_tools(self) -> List:
        """Setup all tools for the place search tool"""
        @tool
        def search_attractions(place:str) -> str:
            """Search attractions of a place"""
            return self._search_place(
                place,
                "google_search_attractions",
                "tavily_search_attractions",
                "attractions",
            )
        
        @tool
        def search_restaurants(place:str) -> str:
            """Search restaurants of a place"""
            return self._search_place(
                place,
                "google_search_restaurants",
                "tavily_search_restaurants",
                "restaurants",
            )
        
        @tool
        def search_activities(place:str) -> str:
            """Search activities of a place"""
            return self._search_place(
                place,
                "google_search_activity",
                "tavily_search_activity",
                "activities",
            )
        
        @tool
        def search_transportation(place:str) -> str:
            """Search transportation of a place"""
            return self._search_place(
                place,
                "google_search_transportation",
                "tavily_search_transportation",
                "modes of transportation available",
            )
        
        return [search_attractions, search_restaurants, search_activities, search_transportation]
