"""
SLM Module - Synthesized Language Model
Combines and synthesizes responses from RAG, KAG, CAG modules
"""

import json
from typing import Dict, Any

class SLMModule:
    def __init__(self):
        """Initialize synthesis weights and templates"""
        self.synthesis_weights = {
            "rag": 0.5,    # Live data gets highest priority
            "kag": 0.3,    # Structured knowledge 
            "cag": 0.2     # Cached fallback data
        }
        
        self.response_templates = self._load_response_templates()
        
    def _load_response_templates(self) -> Dict:
        """Load response templates for different query types"""
        return {
            "complaint": {
                "opening": "I understand you have a complaint about {topic}.",
                "body": "{information}",
                "action": "Here's what you can do: {suggested_action}",
                "contact": "Contact: {contact_info}"
            },
            "information": {
                "opening": "Here's the information about {topic}:",
                "body": "{information}",
                "additional": "For more details: {additional_info}",
                "contact": "Contact: {contact_info}"
            },
            "emergency": {
                "opening": "🚨 This is an emergency situation.",
                "urgent": "IMMEDIATE ACTION: {urgent_action}",
                "contacts": "Emergency contacts: {emergency_contacts}",
                "followup": "Follow-up: {followup_action}"
            },
            "scheme": {
                "opening": "Information about the {scheme_name}:",
                "eligibility": "Eligibility: {eligibility_criteria}",
                "process": "Application process: {application_process}",
                "contact": "For assistance: {contact_info}"
            }
        }

    def synthesize_response(self, query: str, rag_result: Dict, kag_result: Dict, cag_result: Dict) -> str:
        """Main synthesis function combining all module responses"""
        
        # Step 1: Determine primary response source based on success and relevance
        primary_source = self._select_primary_source(rag_result, kag_result, cag_result)
        
        # Step 2: Extract key information from all sources
        synthesis_data = self._extract_synthesis_data(query, rag_result, kag_result, cag_result)
        
        # Step 3: Generate coherent combined response
        synthesized_response = self._generate_synthesized_response(
            query, primary_source, synthesis_data
        )
        
        # Step 4: Apply final formatting and validation
        final_response = self._format_final_response(synthesized_response, synthesis_data)
        
        return final_response

    def _select_primary_source(self, rag_result: Dict, kag_result: Dict, cag_result: Dict) -> str:
        """Select the most reliable source based on success and confidence"""
        
        sources = []
        
        if rag_result.get("success", False):
            sources.append(("rag", rag_result.get("confidence", 0)))
        if kag_result.get("success", False):
            sources.append(("kag", kag_result.get("confidence", 0)))
        if cag_result.get("success", False):
            sources.append(("cag", cag_result.get("confidence", 0)))
            
        if not sources:
            return "fallback"
            
        # Return source with highest confidence
        return max(sources, key=lambda x: x[1])[0]

    def _extract_synthesis_data(self, query: str, rag_result: Dict, kag_result: Dict, cag_result: Dict) -> Dict:
        """Extract and combine data from all sources"""
        
        synthesis_data = {
            "query": query,
            "has_rag": rag_result.get("success", False),
            "has_kag": kag_result.get("success", False), 
            "has_cag": cag_result.get("success", False),
            "responses": [],
            "contacts": [],
            "actions": [],
            "departments": []
        }
        
        # Extract from RAG
        if rag_result.get("success"):
            synthesis_data["responses"].append({
                "source": "live_data",
                "content": rag_result.get("response", ""),
                "weight": self.synthesis_weights["rag"]
            })
            
        # Extract from KAG  
        if kag_result.get("success"):
            synthesis_data["responses"].append({
                "source": "structured_knowledge",
                "content": kag_result.get("response", ""),
                "weight": self.synthesis_weights["kag"]
            })
            if kag_result.get("department"):
                synthesis_data["departments"].append(kag_result["department"])
            if kag_result.get("contact"):
                synthesis_data["contacts"].append(kag_result["contact"])
                
        # Extract from CAG
        if cag_result.get("success"):
            synthesis_data["responses"].append({
                "source": "cached_data", 
                "content": cag_result.get("response", ""),
                "weight": self.synthesis_weights["cag"]
            })
            if cag_result.get("contact"):
                synthesis_data["contacts"].append(cag_result["contact"])
                
        return synthesis_data

    def _generate_synthesized_response(self, query: str, primary_source: str, data: Dict) -> str:
        """Generate coherent response combining multiple sources"""
        
        if not data["responses"]:
            return "I apologize, but I couldn't find specific information about your query. Please contact Chennai Corporation at 1913 for assistance."
            
        # Start with primary response
        primary_response = ""
        supplementary_info = []
        
        # Get primary response content
        for response in data["responses"]:
            if response["source"] == primary_source or (primary_source == "fallback" and not primary_response):
                primary_response = response["content"]
                break
                
        # Collect supplementary information from other sources
        for response in data["responses"]:
            if response["content"] != primary_response and response["content"]:
                supplementary_info.append({
                    "content": response["content"],
                    "source": response["source"]
                })
                
        # Combine responses intelligently
        combined_response = primary_response
        
        # Add relevant supplementary information
        if supplementary_info:
            # Check for non-overlapping useful information
            for supp in supplementary_info:
                supp_content = supp["content"]
                
                # Add if it provides additional value (contacts, procedures, etc.)
                if any(keyword in supp_content.lower() for keyword in 
                       ["contact", "helpline", "process", "procedure", "steps", "₹", "timing"]):
                    
                    if supp_content not in combined_response:
                        combined_response += f"\n\n**Additional Information:** {supp_content}"
                        
        return combined_response

    def _format_final_response(self, response: str, data: Dict) -> str:
        """Apply final formatting and add metadata"""
        
        # Clean up response
        formatted_response = response.strip()
        
        # Add contact information if not already present
        unique_contacts = list(set(data["contacts"]))
        if unique_contacts and not any(contact in formatted_response for contact in unique_contacts):
            contact_section = "\n\n**Contacts:** " + " | ".join(unique_contacts)
            formatted_response += contact_section
            
        # Add department info if relevant
        if data["departments"] and not any(dept in formatted_response for dept in data["departments"]):
            dept_info = f"\n\n**Relevant Department:** {data['departments'][0]}"
            formatted_response += dept_info
            
        # Add helpful suffix for complex queries
        if len(formatted_response.split()) > 100:  # Long response
            formatted_response += "\n\n💡 *For specific assistance, please contact the relevant department or call 1913.*"
            
        return formatted_response

    def _classify_query_intent(self, query: str) -> str:
        """Classify query to select appropriate response template"""
        query_lower = query.lower()
        
        if any(word in query_lower for word in ["emergency", "urgent", "fire", "ambulance"]):
            return "emergency"
        elif any(word in query_lower for word in ["complain", "not working", "problem", "issue"]):
            return "complaint"
        elif any(word in query_lower for word in ["scheme", "subsidy", "benefit", "eligible"]):
            return "scheme"
        else:
            return "information"

    def enhance_response_quality(self, response: str, query_type: str) -> str:
        """Enhance response quality with appropriate tone and structure"""
        
        enhanced_response = response
        
        # Add appropriate opening based on query type
        if query_type == "Complaint":
            if not enhanced_response.startswith(("I understand", "I see that")):
                enhanced_response = f"I understand your concern. {enhanced_response}"
                
        elif query_type == "Emergency Support":
            if not enhanced_response.startswith("🚨"):
                enhanced_response = f"🚨 **URGENT:** {enhanced_response}"
                
        elif query_type == "Information Request":
            if not enhanced_response.startswith(("Here's", "Based on", "According to")):
                enhanced_response = f"Here's the information you need: {enhanced_response}"
                
        # Ensure professional closing
        if not any(ending in enhanced_response.lower() for ending in 
                  ["contact", "assistance", "help", "support", "1913"]):
            enhanced_response += "\n\nFor additional assistance, contact Chennai Corporation at 1913."
            
        return enhanced_response

    def get_confidence_score(self, rag_result: Dict, kag_result: Dict, cag_result: Dict) -> int:
        """Calculate overall confidence score for the synthesized response"""
        
        total_confidence = 0
        total_weight = 0
        
        if rag_result.get("success"):
            confidence = rag_result.get("confidence", 50)
            weight = self.synthesis_weights["rag"]
            total_confidence += confidence * weight
            total_weight += weight
            
        if kag_result.get("success"):
            confidence = kag_result.get("confidence", 70) 
            weight = self.synthesis_weights["kag"]
            total_confidence += confidence * weight
            total_weight += weight
            
        if cag_result.get("success"):
            confidence = kag_result.get("confidence", 60)
            weight = self.synthesis_weights["cag"]
            total_confidence += confidence * weight
            total_weight += weight
            
        if total_weight == 0:
            return 30  # Low confidence fallback
            
        return int(total_confidence / total_weight)