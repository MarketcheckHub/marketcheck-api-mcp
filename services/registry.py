"""
Service registry for managing all API services
"""
from typing import Dict, Any, List, Optional
from services.base import BaseService
from services.car_search import CarSearchService
from services.recent_search import RecentSearchService
from services.price_prediction import PricePredictionService
from services.car_history import CarHistoryService
from services.neovin_decoder import NeoVINDecoderService
from services.uk_car_search import UKCarSearchService
from services.uk_recent_search import UKRecentSearchService

class ServiceRegistry:
    """Central registry for all API services"""
    
    def __init__(self):
        self.services: Dict[str, BaseService] = {}
        self._register_services()
    
    def _register_services(self):
        """Register all available services"""
        # Register car search service
        self.services["car_search"] = CarSearchService()
        
        # Register recent search service
        self.services["recent_search"] = RecentSearchService()
        
        # Register price prediction service
        self.services["price_prediction"] = PricePredictionService()
        
        # Register car history service
        self.services["car_history"] = CarHistoryService()
        
        # Register NeoVIN decoder service
        self.services["neovin_decoder"] = NeoVINDecoderService()
        
        # Register UK services
        self.services["uk_car_search"] = UKCarSearchService()
        self.services["uk_recent_search"] = UKRecentSearchService()
        
        # Future services can be added here:
        # self.services["truck_search"] = TruckSearchService()
        # self.services["motorcycle_search"] = MotorcycleSearchService()
        # etc.
        
    def get_service(self, service_name: str) -> Optional[BaseService]:
        """Get a registered service by name"""
        return self.services.get(service_name)
        
    def get_all_services_info(self) -> List[Dict[str, Any]]:
        """Get information about all registered services"""
        services_info = []
        for name, service in self.services.items():
            try:
                service_info = service.get_service_info()
                services_info.append(service_info)
            except Exception as e:
                # If a service can't provide info, add a basic entry
                services_info.append({
                    "service": name,
                    "error": f"Failed to get service info: {str(e)}"
                })
        return services_info

