from analyzer.concept_tagger import ConceptTagger
from analyzer.bloom_classifier import BloomClassifier
from analyzer.dok_classifier import DOKClassifier
from analyzer.step_estimator import StepEstimator
from analyzer.language_analyzer import LanguageAnalyzer
from analyzer.time_estimator import TimeEstimator
from analyzer.distractor_analyzer import DistractorAnalyzer
from utils.scoring_helpers import normalize_score, get_difficulty_label


class DifficultyEngine:
    """
    Master orchestrator for difficulty analysis.
    Combines all 7 signals to produce final difficulty score and explanation.
    
    Updated to properly integrate enhanced DOK classifier.
    """
    
    def __init__(self):
        self.concept_tagger = ConceptTagger()
        self.bloom_classifier = BloomClassifier()
        self.dok_classifier = DOKClassifier()
        self.step_estimator = StepEstimator()
        self.language_analyzer = LanguageAnalyzer()
        self.time_estimator = TimeEstimator()
        self.distractor_analyzer = DistractorAnalyzer()
    
    def analyze(self, question_data):
        """
        Perform complete difficulty analysis.
        
        Returns:
            Complete analysis with score, label, and explanation
        """
        # Collect all signals
        signals = {}
        
        signals['Concepts'] = self.concept_tagger.tag_concepts(question_data)
        signals['Steps'] = self.step_estimator.estimate_steps(question_data)
        signals['Bloom'] = self.bloom_classifier.classify(question_data)
        signals['DOK'] = self.dok_classifier.classify(question_data)
        signals['Language'] = self.language_analyzer.analyze(question_data)
        signals['Time'] = self.time_estimator.estimate(question_data)
        signals['Distractors'] = self.distractor_analyzer.analyze(question_data)
        
        # Calculate total score
        total_score = sum(signal['score'] for signal in signals.values())
        
        # Normalize to 0-100 scale
        # Max possible: 25+20+20+20+10+10+15 = 120
        normalized_score = normalize_score(total_score, max_score=120)
        
        # Get difficulty label
        difficulty_label = get_difficulty_label(normalized_score)
        
        # Generate explanation
        explanation = self._generate_explanation(signals, difficulty_label, question_data)
        
        # Add DOK-specific insights
        dok_insights = self._generate_dok_insights(signals['DOK'])
        
        return {
            'total_score': normalized_score,
            'difficulty_label': difficulty_label,
            'signals': signals,
            'explanation': explanation,
            'dok_insights': dok_insights
        }
    
    def _generate_explanation(self, signals, label, question_data):
        """Generate human-readable explanation of difficulty."""
        reasons = []
        
        # Concept complexity
        if signals['Concepts']['concept_count'] >= 3:
            reasons.append(f"integrates {signals['Concepts']['concept_count']} distinct concepts")
        
        # Reasoning depth
        if signals['Steps']['step_count'] >= 4:
            reasons.append(f"requires {signals['Steps']['step_count']}-step solution")
        
        # Cognitive level (Bloom's)
        if signals['Bloom']['level'] in ['Analyze', 'Evaluate', 'Create']:
            reasons.append(f"demands {signals['Bloom']['level']}-level thinking")
        
        # DOK depth (NEW - more prominent)
        dok_level = signals['DOK']['level']
        if dok_level >= 3:
            reasons.append(f"requires DOK {dok_level} (strategic/extended thinking)")
        elif dok_level == 2:
            reasons.append(f"requires DOK {dok_level} (skill application)")
        
        # Time pressure
        if signals['Time']['time_minutes'] >= 4:
            reasons.append(f"requires ~{signals['Time']['time_minutes']} minutes")
        
        # Build explanation
        if not reasons:
            explanation = f"This question is {label} with standard difficulty characteristics."
        else:
            explanation = f"This question is {label} because it {', '.join(reasons)}."
        
        return explanation
    
    def _generate_dok_insights(self, dok_signal):
        """
        Generate DOK-specific insights for educators.
        
        Helps understand cognitive depth alignment.
        """
        level = dok_signal['level']
        
        insights = {
            'dok_level': level,
            'cognitive_depth': self._get_dok_description(level),
            'cbse_alignment': self._get_cbse_alignment(level),
            'student_requirement': self._get_student_requirement(level)
        }
        
        return insights
    
    def _get_dok_description(self, level):
        """Get detailed DOK description."""
        descriptions = {
            1: "Recall and Reproduction - Students need to remember or recognize facts",
            2: "Skills and Concepts - Students need to apply learned concepts or skills",
            3: "Strategic Thinking - Students need to reason, plan, and use evidence",
            4: "Extended Thinking - Students need to investigate, design, or synthesize"
        }
        return descriptions.get(level, "Unknown")
    
    def _get_cbse_alignment(self, level):
        """Get CBSE paper distribution alignment."""
        alignments = {
            1: "Typically 30-40% of CBSE paper (foundational questions)",
            2: "Typically 30-40% of CBSE paper (core competency questions)",
            3: "Typically 20-30% of CBSE paper (higher-order thinking)",
            4: "Rare in CBSE papers (projects/investigative tasks)"
        }
        return alignments.get(level, "Unknown")
    
    def _get_student_requirement(self, level):
        """Get what students need to demonstrate."""
        requirements = {
            1: "Memorization and basic recognition",
            2: "Understanding and application of concepts",
            3: "Analysis, reasoning, and justification",
            4: "Creativity, design, and real-world connection"
        }
        return requirements.get(level, "Unknown")