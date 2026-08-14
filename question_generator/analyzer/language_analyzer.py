try:
    import textstat
except ImportError:
    textstat = None


class LanguageAnalyzer:
    """
    Analyzes linguistic complexity of question text.
    Uses Flesch-Kincaid readability score.
    """
    
    def analyze(self, question_data):
        """
        Calculate linguistic complexity.
        
        Returns:
            dict with FK score and points
        """
        question_text = question_data.get('question', '')
        
        if textstat:
            fk_score = textstat.flesch_kincaid_grade(question_text)
        else:
            # Fallback: estimate from word count and technical terms
            words = question_text.split()
            technical_words = sum(1 for w in words if len(w) > 8)
            fk_score = 7 + (technical_words / len(words)) * 10 if words else 8
        
        # Scoring
        if fk_score <= 7:
            score = 4
        elif fk_score <= 10:
            score = 7
        else:
            score = 10
        
        return {
            'fk_score': round(fk_score, 1),
            'score': score,
            'description': f"FK Grade {round(fk_score, 1)}"
        }