class ScoringEngine:
    """
    Calculates authenticity score based on detected inconsistencies.
    """
    
    def __init__(self):
        self.weights = {
            'High': 40,
            'Medium': 20,
            'Low': 10
        }

    def calculate_score(self, findings):
        if not findings:
            return 0, "Likely Authentic"
        
        total_score = 0
        for finding in findings:
            total_score += self.weights.get(finding['severity'], 10)
            
        # Cap at 100
        total_score = min(total_score, 100)
        
        if total_score <= 30:
            verdict = "Likely Authentic"
        elif total_score <= 60:
            verdict = "Suspicious"
        else:
            verdict = "Likely Deepfake"
            
        return total_score, verdict
