import re


class BloomClassifier:
    """
    Classifies questions according to Bloom's Taxonomy.
    
    Levels:
    - Remember (5 pts): Recall facts
    - Understand (8 pts): Explain ideas
    - Apply (12 pts): Use in new situations
    - Analyze (16 pts): Break down complex info
    - Evaluate (18 pts): Justify decisions
    - Create (20 pts): Produce new work
    """
    
    def __init__(self):
        self.keyword_map = {
            'Remember': ['define', 'list', 'name', 'state', 'what is', 'recall', 'identify'],
            'Understand': ['explain', 'describe', 'summarize', 'interpret', 'classify', 'compare'],
            'Apply': ['calculate', 'solve', 'use', 'demonstrate', 'apply', 'compute', 'find'],
            'Analyze': ['analyze', 'examine', 'investigate', 'categorize', 'differentiate', 'derive'],
            'Evaluate': ['evaluate', 'justify', 'critique', 'assess', 'judge', 'recommend'],
            'Create': ['design', 'construct', 'develop', 'formulate', 'compose', 'devise']
        }
        
        self.scores = {
            'Remember': 5,
            'Understand': 8,
            'Apply': 12,
            'Analyze': 16,
            'Evaluate': 18,
            'Create': 20
        }
    
    def classify(self, question_data):
        """
        Classify question into Bloom's taxonomy level.
        
        Returns:
            dict with level and score
        """
        question_text = question_data.get('question', '').lower()
        
        # Check for keywords
        detected_level = 'Apply'  # Default for calculation questions
        
        for level, keywords in self.keyword_map.items():
            for keyword in keywords:
                if keyword in question_text:
                    detected_level = level
                    break
            if detected_level != 'Apply':
                break
        
        # Check difficulty for refinement
        target_diff = question_data.get('target_difficulty', 'Medium')
        
        if target_diff == 'Hard' and detected_level in ['Remember', 'Understand']:
            detected_level = 'Analyze'
        elif target_diff == 'Easy' and detected_level in ['Analyze', 'Evaluate', 'Create']:
            detected_level = 'Apply'
        
        return {
            'level': detected_level,
            'score': self.scores[detected_level],
            'description': f"Bloom's {detected_level}"
        }


# ============================================================================
# FILE: analyzer/dok_classifier.py
# ============================================================================


class DOKClassifier:
    """
    Classifies questions using Webb's Depth of Knowledge (DOK).
    
    Levels:
    - DOK 1 (5 pts): Recall & Reproduction
    - DOK 2 (10 pts): Skills & Concepts
    - DOK 3 (15 pts): Strategic Thinking
    - DOK 4 (20 pts): Extended Thinking
    """
    
    def __init__(self):
        self.scores = {
            1: 5,
            2: 10,
            3: 15,
            4: 20
        }
    
    def classify(self, question_data):
        """
        Determine DOK level based on cognitive complexity.
        
        Returns:
            dict with DOK level and score
        """
        # Infer from difficulty and steps
        target_diff = question_data.get('target_difficulty', 'Medium')
        question_text = question_data.get('question', '').lower()
        
        # Heuristic classification
        if target_diff == 'Easy':
            # Simple recall or one-step application
            if any(word in question_text for word in ['define', 'what is', 'state']):
                dok_level = 1
            else:
                dok_level = 2
        
        elif target_diff == 'Medium':
            # Multi-step or strategic
            dok_level = 2
            if any(word in question_text for word in ['analyze', 'compare', 'investigate']):
                dok_level = 3
        
        else:  # Hard
            # Strategic or extended reasoning
            dok_level = 3
            if any(word in question_text for word in ['design', 'develop', 'prove']):
                dok_level = 4
        
        return {
            'level': dok_level,
            'score': self.scores[dok_level],
            'description': f"DOK Level {dok_level} ({'Recall' if dok_level == 1 else 'Skills' if dok_level == 2 else 'Strategic' if dok_level == 3 else 'Extended'})"
        }