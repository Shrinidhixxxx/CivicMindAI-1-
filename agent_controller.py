"""
CivicMindAI Agent Controller
Orchestrates RAG, KAG, CAG modules with AutoML routing
"""

import json
import re
from datetime import datetime
from typing import Dict, Any

from rag_module import RAGModule
from kag_module import KAGModule
from cag_module import CAGModule
from slm_module import SLMModule

class AgentController:
    def __init__(self):
        """Initialize all AI modules"""
        self.rag = RAGModule()
        self.kag = KAGModule()
        self.cag = CAGModule()
        self.slm = SLMModule()
        
        # Query classification patterns
        self.complaint_patterns = [
            r'\b(complain|not working|broken|damaged|delayed|overflow|leak|cut|problem|issue)\b',
            r'\b(garbage|waste|sewage|pothole|streetlight|water|electricity)\b.*\b(not|no|delay|problem)\b'
        ]
        
        self.emergency_patterns = [
            r'\b(emergency|urgent|fire|flood|tree.*fell|accident|danger)\b',
            r'\b(ambulance|police|disaster|immediate|help|sos)\b'
        ]
        
        self.scheme_patterns = [
            r'\b(scheme|subsidy|benefit|eligible|apply|registration|enroll)\b',
            r'\b(kudimaramathu|smart.*city|rainwater.*harvest|solar)\b'
        ]
        
        self.info_patterns = [
            r'\b(how to|where|when|what|which|who|process|procedure|steps)\b',
            r'\b(certificate|license|tax|bill|contact|helpline|department)\b'
        ]

    def classify_query(self, query: str) -> str:
        """AutoML-style query classification"""
        query_lower = query.lower()
        
        if any(re.search(pattern, query_lower, re.IGNORECASE) for pattern in self.emergency_patterns):
            return "Emergency Support"
        elif any(re.search(pattern, query_lower, re.IGNORECASE) for pattern in self.complaint_patterns):
            return "Complaint"
        elif any(re.search(pattern, query_lower, re.IGNORECASE) for pattern in self.scheme_patterns):
            return "Scheme Query"
        elif any(re.search(pattern, query_lower, re.IGNORECASE) for pattern in self.info_patterns):
            return "Information Request"
        elif any(word in query_lower for word in ["suggest", "feedback", "improve", "recommend"]):
            return "Suggestion/Feedback"
        else:
            return "Policy Clarification"

    def route_query(self, query: str) -> Dict[str, Any]:
        """Main query routing with hybrid RAG+KAG+CAG approach"""
        
        # Step 1: Classify query type
        query_type = self.classify_query(query)
        
        # Step 2: Try RAG first for dynamic/current data
        rag_result = self.rag.retrieve_and_generate(query)
        
        # Step 3: Enhance with KAG for structured reasoning
        kag_result = self.kag.knowledge_augmented_response(query, query_type)
        
        # Step 4: Fallback to CAG for cached/offline data
        cag_result = self.cag.get_cached_response(query, query_type)
        
        # Step 5: Synthesize with SLM for final response
        final_response = self.slm.synthesize_response(query, rag_result, kag_result, cag_result)
        
        # Determine confidence and source
        confidence = self._calculate_confidence(rag_result, kag_result, cag_result)
        source = self._determine_source(rag_result, kag_result, cag_result)
        
        # Structure final response
        structured_response = {
            "query_type": query_type,
            "department": self._extract_department(query, kag_result),
            "retrieved_info": final_response,
            "suggested_action": self._generate_action(query_type, final_response),
            "contact": self._get_contact_info(query, kag_result, cag_result),
            "confidence": confidence,
            "source": source,
            "timestamp": datetime.now().isoformat(),
            "response_text": final_response
        }
        
        return structured_response

    def _calculate_confidence(self, rag_result, kag_result, cag_result) -> int:
        """Calculate confidence based on result quality"""
        confidence = 50  # Base confidence
        
        if rag_result.get("success", False):
            confidence += 30
        if kag_result.get("success", False):
            confidence += 15  
        if cag_result.get("success", False):
            confidence += 5
            
        return min(confidence, 95)  # Cap at 95%

    def _determine_source(self, rag_result, kag_result, cag_result) -> str:
        """Determine primary source of information"""
        sources = []
        if rag_result.get("success", False):
            sources.append("RAG")
        if kag_result.get("success", False):
            sources.append("KAG")
        if cag_result.get("success", False):
            sources.append("CAG")
            
        return " + ".join(sources) if sources else "Fallback"

    def _extract_department(self, query: str, kag_result: Dict) -> str:
        """Extract relevant department from query and KAG results"""
        if kag_result.get("department"):
            return kag_result["department"]
            
        query_lower = query.lower()
        
        # Department mapping
        dept_keywords = {
            "Solid Waste Management": ["garbage", "waste", "trash", "collection", "dustbin"],
            "Water Supply": ["water", "supply", "pressure", "quality", "connection"],
            "Electricity Board": ["electricity", "power", "streetlight", "outage", "eb"],
            "Roads & Infrastructure": ["road", "pothole", "traffic", "signal", "construction"],
            "Revenue Department": ["property tax", "tax", "receipt", "payment", "assessment"],
            "Health Department": ["mosquito", "breeding", "sanitation", "health", "disease"],
            "Fire & Rescue": ["fire", "emergency", "rescue", "ambulance"],
            "Corporation": ["certificate", "license", "permit", "registration"]
        }
        
        for dept, keywords in dept_keywords.items():
            if any(keyword in query_lower for keyword in keywords):
                return dept
                
        return "General Administration"

    def _generate_action(self, query_type: str, response: str) -> str:
        """Generate appropriate action based on query type"""
        actions = {
            "Complaint": "File a complaint through Chennai Corporation portal or call 1913",
            "Information Request": "Visit the relevant department office or check official website",
            "Scheme Query": "Apply through official government portal or visit nearest service center",
            "Emergency Support": "Call emergency helpline immediately and follow safety protocols",
            "Suggestion/Feedback": "Submit feedback through citizen portal or grievance system",
            "Policy Clarification": "Contact the concerned department or refer to official policy documents"
        }
        
        return actions.get(query_type, "Contact relevant department for assistance")

    def _get_contact_info(self, query: str, kag_result: Dict, cag_result: Dict) -> str:
        """Get appropriate contact information"""
        
        # Priority: KAG structured contact, then CAG cached contact
        if kag_result.get("contact"):
            return kag_result["contact"]
        if cag_result.get("contact"):
            return cag_result["contact"]
            
        # Fallback contact mapping
        query_lower = query.lower()
        
        if any(word in query_lower for word in ["emergency", "fire", "ambulance"]):
            return "Fire: 101 | Police: 100 | Ambulance: 108"
        elif any(word in query_lower for word in ["garbage", "waste"]):
            return "Solid Waste: 1913 | WhatsApp: 9445470011"
        elif any(word in query_lower for word in ["water", "supply"]):
            return "Metro Water: 044-45671200 | Emergency: 044-25619417"
        elif any(word in query_lower for word in ["electricity", "power", "streetlight"]):
            return "TNEB: 94987-94987 | Chennai: 044-25676400"
        elif any(word in query_lower for word in ["tax", "property", "revenue"]):
            return "Revenue Dept: 044-25619515 | Online: chennaicorporation.gov.in"
        else:
            return "Chennai Corporation Helpline: 1913 | Website: chennaicorporation.gov.in"