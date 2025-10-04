"""
KAG Module - Knowledge-Augmented Generation
Structured civic knowledge graph reasoning for Chennai civic services
"""

import json
from typing import Dict, Any, List

class KAGModule:
    def __init__(self):
        """Initialize Knowledge Graph for Chennai civic services"""
        self.knowledge_graph = self._build_civic_knowledge_graph()
        self.department_hierarchy = self._build_department_structure()
        self.service_mapping = self._build_service_mapping()

    def _build_civic_knowledge_graph(self) -> Dict:
        """Build structured knowledge graph of civic services"""
        return {
            "departments": {
                "solid_waste": {
                    "name": "Solid Waste Management",
                    "head": "Chief Engineer (SWM)",
                    "services": ["garbage_collection", "waste_segregation", "composting", "recycling"],
                    "contact": "1913",
                    "zones": 15,
                    "contractors": ["Ramky", "IL&FS", "Neel Metal"]
                },
                "water_supply": {
                    "name": "Chennai Metro Water Supply & Sewerage Board",
                    "head": "Managing Director",
                    "services": ["water_supply", "new_connections", "billing", "quality_testing"],
                    "contact": "044-45671200",
                    "coverage": "426 sq km",
                    "sources": ["Veeranam", "Krishna", "Desalination"]
                },
                "electricity": {
                    "name": "Tamil Nadu Electricity Board (TNEB)",
                    "head": "Chief Engineer (Chennai)",
                    "services": ["power_supply", "new_connections", "streetlights", "billing"],
                    "contact": "94987-94987",
                    "divisions": 8,
                    "substations": 245
                },
                "roads": {
                    "name": "Roads & Infrastructure",
                    "head": "Chief Engineer (Roads)",
                    "services": ["road_maintenance", "pothole_filling", "traffic_signals", "bridges"],
                    "contact": "044-25619000",
                    "road_length": "2847 km",
                    "bridges": 156
                },
                "revenue": {
                    "name": "Revenue Department",
                    "head": "Commissioner",
                    "services": ["property_tax", "trade_license", "building_permits", "land_records"],
                    "contact": "044-25619515", 
                    "online_portal": "chennaicorporation.gov.in",
                    "assessment_units": 1200000
                },
                "health": {
                    "name": "Public Health Department", 
                    "head": "City Health Officer",
                    "services": ["disease_control", "sanitation", "food_safety", "hospitals"],
                    "contact": "044-25619671",
                    "hospitals": 23,
                    "health_centers": 147
                }
            },
            "emergency_services": {
                "fire_rescue": {
                    "name": "Tamil Nadu Fire & Rescue Services",
                    "contact": "101",
                    "stations": 32,
                    "response_time": "8-12 minutes",
                    "equipment": ["Fire engines", "Ambulances", "Rescue vehicles"]
                },
                "police": {
                    "name": "Chennai City Police",
                    "contact": "100",
                    "stations": 121,
                    "divisions": 4,
                    "traffic_police": "044-28447777"
                },
                "ambulance": {
                    "name": "108 Emergency Response Service",
                    "contact": "108", 
                    "availability": "24/7",
                    "coverage": "All zones",
                    "response_time": "15-20 minutes"
                }
            }
        }

    def _build_department_structure(self) -> Dict:
        """Build hierarchical department structure"""
        return {
            "Corporation Commissioner": {
                "Deputy Commissioner": {
                    "Assistant Commissioner": {
                        "Zone Officers": ["Zone 1-15"],
                        "Ward Officers": ["Ward 1-200"]
                    }
                },
                "Chief Engineers": {
                    "SWM": "Solid Waste Management", 
                    "Water": "Water Supply",
                    "Roads": "Roads & Infrastructure",
                    "Health": "Public Health"
                }
            }
        }

    def _build_service_mapping(self) -> Dict:
        """Map services to departments and processes"""
        return {
            "garbage_collection": {
                "department": "Solid Waste Management",
                "process": ["Report complaint", "Assign contractor", "Schedule pickup", "Resolve"],
                "sla": "24 hours",
                "contact": "1913"
            },
            "water_connection": {
                "department": "Chennai Metro Water",
                "process": ["Application", "Site inspection", "Estimate", "Payment", "Connection"],
                "sla": "15 days",
                "contact": "044-45671200"
            },
            "property_tax": {
                "department": "Revenue Department", 
                "process": ["Assessment", "Demand notice", "Payment", "Receipt"],
                "sla": "Immediate online",
                "contact": "044-25619515"
            },
            "streetlight": {
                "department": "Tamil Nadu Electricity Board",
                "process": ["Complaint", "Site inspection", "Material procurement", "Repair"],
                "sla": "72 hours",
                "contact": "94987-94987"
            },
            "birth_certificate": {
                "department": "Revenue Department",
                "process": ["Application", "Document verification", "Approval", "Certificate issue"],
                "sla": "7 days",
                "contact": "044-25619515"
            }
        }

    def knowledge_augmented_response(self, query: str, query_type: str) -> Dict[str, Any]:
        """Generate response using structured knowledge reasoning"""
        
        # Step 1: Identify relevant knowledge entities
        entities = self._extract_entities(query)
        
        # Step 2: Navigate knowledge graph
        relevant_knowledge = self._navigate_knowledge_graph(entities)
        
        # Step 3: Apply reasoning rules
        reasoned_response = self._apply_reasoning(query, query_type, relevant_knowledge)
        
        if not relevant_knowledge:
            return {"success": False, "response": "No structured knowledge found"}
            
        return {
            "success": True,
            "response": reasoned_response,
            "department": relevant_knowledge.get("department", "General"),
            "contact": relevant_knowledge.get("contact", "1913"),
            "process": relevant_knowledge.get("process", []),
            "sla": relevant_knowledge.get("sla", "As per rules"),
            "source": "KAG - Civic Knowledge Graph",
            "confidence": 80
        }

    def _extract_entities(self, query: str) -> List[str]:
        """Extract civic entities from query"""
        query_lower = query.lower()
        entities = []
        
        # Service entities
        service_keywords = {
            "garbage_collection": ["garbage", "waste", "trash", "collection", "pickup"],
            "water_supply": ["water", "supply", "pressure", "quality", "connection"],
            "streetlight": ["streetlight", "street light", "lamp", "lighting"],
            "property_tax": ["property tax", "tax", "assessment", "payment"],
            "birth_certificate": ["birth", "certificate", "birth certificate"],
            "road_maintenance": ["road", "pothole", "repair", "maintenance"],
            "health_services": ["hospital", "health", "disease", "sanitation"]
        }
        
        for service, keywords in service_keywords.items():
            if any(keyword in query_lower for keyword in keywords):
                entities.append(service)
        
        # Department entities  
        dept_keywords = {
            "solid_waste": ["solid waste", "swm", "garbage"],
            "water_supply": ["metro water", "water board", "cmwssb"],
            "electricity": ["tneb", "electricity", "power", "eb"],
            "revenue": ["revenue", "corporation", "tax"],
            "health": ["health", "hospital", "medical"]
        }
        
        for dept, keywords in dept_keywords.items():
            if any(keyword in query_lower for keyword in keywords):
                entities.append(dept)
                
        return entities

    def _navigate_knowledge_graph(self, entities: List[str]) -> Dict[str, Any]:
        """Navigate knowledge graph to find relevant information"""
        if not entities:
            return {}
            
        # Priority: Service mapping first, then department info
        for entity in entities:
            if entity in self.service_mapping:
                return self.service_mapping[entity]
                
        # Check department knowledge
        for entity in entities:
            if entity in self.knowledge_graph["departments"]:
                dept_info = self.knowledge_graph["departments"][entity]
                return {
                    "department": dept_info["name"],
                    "contact": dept_info["contact"],
                    "services": dept_info["services"],
                    "head": dept_info["head"]
                }
                
        return {}

    def _apply_reasoning(self, query: str, query_type: str, knowledge: Dict) -> str:
        """Apply reasoning rules to generate contextual response"""
        
        if not knowledge:
            return "I don't have specific knowledge about this query."
            
        query_lower = query.lower()
        response_parts = []
        
        # Add department information
        if knowledge.get("department"):
            response_parts.append(f"This falls under {knowledge['department']}.")
            
        # Add process information for procedural queries
        if "how" in query_lower and knowledge.get("process"):
            process_steps = " → ".join(knowledge["process"])
            response_parts.append(f"The process is: {process_steps}.")
            
        # Add SLA information
        if knowledge.get("sla"):
            response_parts.append(f"Expected resolution time: {knowledge['sla']}.")
            
        # Add contact information
        if knowledge.get("contact"):
            response_parts.append(f"Contact: {knowledge['contact']}.")
            
        # Add specific reasoning based on query type
        if query_type == "Complaint":
            response_parts.append("You can file a complaint through the official portal or helpline.")
        elif query_type == "Information Request":
            response_parts.append("For detailed information, visit the department office or website.")
        elif query_type == "Scheme Query":
            response_parts.append("Check eligibility criteria and apply through official channels.")
            
        return " ".join(response_parts) if response_parts else "Please contact the relevant department for assistance."

    def get_department_info(self, department: str) -> Dict[str, Any]:
        """Get detailed department information"""
        return self.knowledge_graph["departments"].get(department, {})
        
    def get_service_process(self, service: str) -> List[str]:
        """Get step-by-step process for a service"""
        return self.service_mapping.get(service, {}).get("process", [])