"""
CAG Module - Cache-Augmented Generation
Offline cached static data for Chennai civic services
"""

import json
from typing import Dict, Any

class CAGModule:
    def __init__(self):
        """Initialize cached civic data"""
        self.cached_data = self._load_cached_responses()
        self.emergency_contacts = self._load_emergency_contacts()
        self.static_procedures = self._load_static_procedures()
        self.ward_info = self._load_ward_information()

    def _load_cached_responses(self) -> Dict:
        """Load frequently asked questions and responses"""
        return {
            "helplines": {
                "general": "1913 - Chennai Corporation Helpline",
                "water": "044-45671200 - Metro Water Helpline", 
                "electricity": "94987-94987 - TNEB Helpline",
                "fire": "101 - Fire & Rescue Services",
                "police": "100 - Police Control Room",
                "ambulance": "108 - Emergency Medical Services",
                "women_helpline": "1091 - Women Helpline",
                "child_helpline": "1098 - Child Helpline",
                "tourist_helpline": "1363 - Tourist Helpline"
            },
            "common_procedures": {
                "birth_certificate": {
                    "documents": ["Hospital discharge summary", "Parents' ID", "Address proof"],
                    "process": "Apply at Registrar Office or online",
                    "fee": "₹10 for first copy",
                    "time": "7 working days"
                },
                "death_certificate": {
                    "documents": ["Medical certificate", "ID proof", "Address proof"], 
                    "process": "Apply within 21 days at Registrar Office",
                    "fee": "₹10 for first copy",
                    "time": "7 working days"
                },
                "property_tax_payment": {
                    "methods": ["Online portal", "Bank payment", "Corporation office"],
                    "portal": "chennaicorporation.gov.in/propertytax",
                    "due_dates": "Half yearly - April 30, October 31",
                    "penalty": "1% per month for delayed payment"
                },
                "trade_license": {
                    "categories": ["Shops", "Hotels", "Industries", "Medical"],
                    "validity": "1 year",
                    "renewal": "Before expiry date", 
                    "fee": "₹500 - ₹5000 based on category"
                }
            },
            "office_timings": {
                "corporation_offices": "Monday-Friday: 10:00 AM - 5:00 PM",
                "zone_offices": "Monday-Saturday: 9:30 AM - 5:30 PM", 
                "metro_water": "Monday-Friday: 9:30 AM - 5:30 PM",
                "revenue_offices": "Monday-Friday: 10:00 AM - 5:00 PM",
                "saturday_timing": "10:00 AM - 1:00 PM (Selected offices)"
            }
        }

    def _load_emergency_contacts(self) -> Dict:
        """Load emergency contact information"""
        return {
            "medical_emergency": {
                "ambulance": "108",
                "apollo_hospital": "044-28296789",
                "stanley_hospital": "044-25281341", 
                "govt_general_hospital": "044-25305000",
                "poison_control": "044-26201218"
            },
            "fire_emergency": {
                "fire_control_room": "101",
                "chennai_fire_headquarters": "044-28527004",
                "anna_nagar_fire": "044-26157789",
                "mylapore_fire": "044-24985678"
            },
            "police_emergency": {
                "control_room": "100",
                "traffic_police": "044-28447777",
                "women_safety": "1091",
                "cyber_crime": "155620"
            },
            "disaster_management": {
                "chennai_disaster_helpline": "044-25619515",
                "flood_control": "044-25619000",
                "cyclone_warning": "044-25361721",
                "relief_camps": "1070"
            }
        }

    def _load_static_procedures(self) -> Dict:
        """Load standard operating procedures"""
        return {
            "complaint_filing": {
                "online": "chennaicorporation.gov.in → Grievances",
                "phone": "Call 1913 and provide details",
                "offline": "Visit nearest zone office with written complaint",
                "follow_up": "Note complaint number for tracking"
            },
            "document_verification": {
                "acceptable_id": ["Aadhaar", "Voter ID", "Passport", "Driving License"],
                "address_proof": ["Aadhaar", "Utility bill", "Rent agreement", "Bank statement"],
                "income_proof": ["Salary slip", "Income certificate", "ITR", "Bank statement"]
            },
            "online_services": {
                "property_tax": "chennaicorporation.gov.in/propertytax",
                "birth_certificate": "tnreginet.gov.in",
                "water_bill": "chennaimetrowater.gov.in", 
                "electricity_bill": "tnebnet.org",
                "grievances": "chennaicorporation.gov.in/grievances"
            }
        }

    def _load_ward_information(self) -> Dict:
        """Load ward-wise contact information"""
        return {
            "total_wards": 200,
            "zones": 15,
            "sample_wards": {
                "ward_110": {
                    "zone": "Zone 7",
                    "ward_officer": "Mr. Kumar",
                    "contact": "9444123456",
                    "areas": ["T.Nagar", "Panagal Park", "Habibullah Road"]
                },
                "ward_85": {
                    "zone": "Zone 5", 
                    "ward_officer": "Ms. Priya",
                    "contact": "9444234567",
                    "areas": ["Adyar", "Kasturibai Nagar", "C.P.Ramaswamy Road"]
                },
                "ward_142": {
                    "zone": "Zone 9",
                    "ward_officer": "Mr. Ravi",
                    "contact": "9444345678", 
                    "areas": ["Velachery", "Vijaynagar", "Taramani"]
                }
            },
            "zone_contacts": {
                "zone_1": "044-25619001",
                "zone_7": "044-25619007", 
                "zone_9": "044-25619009"
            }
        }

    def get_cached_response(self, query: str, query_type: str) -> Dict[str, Any]:
        """Get response from cached data"""
        
        query_lower = query.lower()
        
        # Check for emergency queries first
        if any(word in query_lower for word in ["emergency", "urgent", "fire", "ambulance", "police"]):
            return self._handle_emergency_query(query_lower)
            
        # Check for helpline queries
        if any(word in query_lower for word in ["helpline", "contact", "number", "phone"]):
            return self._handle_helpline_query(query_lower)
            
        # Check for procedure queries
        if any(word in query_lower for word in ["how to", "process", "procedure", "steps"]):
            return self._handle_procedure_query(query_lower)
            
        # Check for ward-specific queries
        if "ward" in query_lower:
            return self._handle_ward_query(query_lower)
            
        # Check for office timing queries
        if any(word in query_lower for word in ["timing", "hours", "open", "close"]):
            return self._handle_timing_query()
            
        return {"success": False, "response": "No cached data available"}

    def _handle_emergency_query(self, query: str) -> Dict[str, Any]:
        """Handle emergency-related queries"""
        response = "🚨 **EMERGENCY CONTACTS** 🚨\n\n"
        
        if "fire" in query:
            contacts = self.emergency_contacts["fire_emergency"]
            response += f"🔥 **Fire Emergency:**\n"
            for service, number in contacts.items():
                response += f"• {service.replace('_', ' ').title()}: {number}\n"
        elif "ambulance" in query or "medical" in query:
            contacts = self.emergency_contacts["medical_emergency"] 
            response += f"🚑 **Medical Emergency:**\n"
            for service, number in contacts.items():
                response += f"• {service.replace('_', ' ').title()}: {number}\n"
        elif "police" in query:
            contacts = self.emergency_contacts["police_emergency"]
            response += f"🚓 **Police Emergency:**\n" 
            for service, number in contacts.items():
                response += f"• {service.replace('_', ' ').title()}: {number}\n"
        else:
            # All emergency contacts
            response += f"🔥 **Fire:** 101\n🚑 **Ambulance:** 108\n🚓 **Police:** 100\n"
            response += f"👩 **Women Helpline:** 1091\n🧒 **Child Helpline:** 1098"
            
        return {
            "success": True,
            "response": response,
            "contact": "Multiple emergency numbers provided",
            "source": "CAG - Emergency Cache"
        }

    def _handle_helpline_query(self, query: str) -> Dict[str, Any]:
        """Handle helpline contact queries"""
        helplines = self.cached_data["helplines"]
        
        if "water" in query:
            contact = helplines["water"]
        elif "electricity" in query or "power" in query:
            contact = helplines["electricity"]
        elif "general" in query or "corporation" in query:
            contact = helplines["general"]
        else:
            # Provide all major helplines
            response = "📞 **IMPORTANT HELPLINES:**\n\n"
            for service, number in helplines.items():
                response += f"• {service.replace('_', ' ').title()}: {number}\n"
            return {
                "success": True,
                "response": response,
                "contact": "Multiple helpline numbers",
                "source": "CAG - Helpline Cache"
            }
            
        return {
            "success": True,
            "response": f"Contact: {contact}",
            "contact": contact,
            "source": "CAG - Helpline Cache"
        }

    def _handle_procedure_query(self, query: str) -> Dict[str, Any]:
        """Handle procedure-related queries"""
        procedures = self.cached_data["common_procedures"]
        
        if "birth" in query and "certificate" in query:
            proc = procedures["birth_certificate"]
            response = f"**Birth Certificate Process:**\n"
            response += f"• Documents: {', '.join(proc['documents'])}\n"
            response += f"• Process: {proc['process']}\n"
            response += f"• Fee: {proc['fee']}\n• Time: {proc['time']}"
        elif "death" in query and "certificate" in query:
            proc = procedures["death_certificate"] 
            response = f"**Death Certificate Process:**\n"
            response += f"• Documents: {', '.join(proc['documents'])}\n"
            response += f"• Process: {proc['process']}\n"
            response += f"• Fee: {proc['fee']}\n• Time: {proc['time']}"
        elif "property" in query and "tax" in query:
            proc = procedures["property_tax_payment"]
            response = f"**Property Tax Payment:**\n"
            response += f"• Methods: {', '.join(proc['methods'])}\n"
            response += f"• Portal: {proc['portal']}\n"
            response += f"• Due dates: {proc['due_dates']}\n"
            response += f"• Penalty: {proc['penalty']}"
        elif "trade" in query and "license" in query:
            proc = procedures["trade_license"]
            response = f"**Trade License:**\n"
            response += f"• Categories: {', '.join(proc['categories'])}\n"
            response += f"• Validity: {proc['validity']}\n"
            response += f"• Fee: {proc['fee']}"
        else:
            return {"success": False, "response": "Procedure not found in cache"}
            
        return {
            "success": True,
            "response": response,
            "contact": "Visit relevant department",
            "source": "CAG - Procedure Cache"
        }

    def _handle_ward_query(self, query: str) -> Dict[str, Any]:
        """Handle ward-specific queries"""
        # Extract ward number if mentioned
        import re
        ward_match = re.search(r'ward\s*(\d+)', query)
        
        if ward_match:
            ward_num = ward_match.group(1)
            ward_key = f"ward_{ward_num}"
            
            if ward_key in self.ward_info["sample_wards"]:
                ward_data = self.ward_info["sample_wards"][ward_key]
                response = f"**Ward {ward_num} Information:**\n"
                response += f"• Zone: {ward_data['zone']}\n"
                response += f"• Ward Officer: {ward_data['ward_officer']}\n"
                response += f"• Contact: {ward_data['contact']}\n" 
                response += f"• Areas: {', '.join(ward_data['areas'])}"
            else:
                response = f"Ward {ward_num} information not in cache. Contact Zone office or call 1913."
        else:
            response = f"Chennai has {self.ward_info['total_wards']} wards across {self.ward_info['zones']} zones. Please specify ward number for detailed information."
            
        return {
            "success": True,
            "response": response,
            "contact": "Ward office or 1913",
            "source": "CAG - Ward Cache"
        }

    def _handle_timing_query(self) -> Dict[str, Any]:
        """Handle office timing queries"""
        timings = self.cached_data["office_timings"]
        
        response = "🕐 **OFFICE TIMINGS:**\n\n"
        for office, timing in timings.items():
            response += f"• {office.replace('_', ' ').title()}: {timing}\n"
            
        return {
            "success": True,
            "response": response,
            "contact": "Visit during office hours",
            "source": "CAG - Timing Cache"
        }

    def get_emergency_contact(self, emergency_type: str) -> str:
        """Get specific emergency contact"""
        return self.emergency_contacts.get(emergency_type, {})
        
    def is_query_cached(self, query: str) -> bool:
        """Check if query can be answered from cache"""
        cache_keywords = [
            "helpline", "contact", "emergency", "timing", "procedure", 
            "certificate", "tax payment", "ward", "office hours"
        ]
        return any(keyword in query.lower() for keyword in cache_keywords)