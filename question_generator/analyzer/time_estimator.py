
class TimeEstimator:
    """
    Estimates time required to solve the question.
    Based on CBSE and JEE timing norms.
    """
    
    def estimate(self, question_data):
        """
        Estimate solving time in minutes.
        
        Returns:
            dict with time estimate and score
        """
        # Factors: difficulty, steps, complexity
        target_diff = question_data.get('target_difficulty', 'Medium')
        
        # Base time from difficulty
        if target_diff == 'Easy':
            base_time = 1.5
        elif target_diff == 'Medium':
            base_time = 3
        else:
            base_time = 5
        
        # Scoring
        if base_time < 1:
            score = 3
        elif base_time <= 3:
            score = 7
        else:
            score = 10
        
        return {
            'time_minutes': base_time,
            'score': score,
            'description': f"~{base_time} minutes"
        }