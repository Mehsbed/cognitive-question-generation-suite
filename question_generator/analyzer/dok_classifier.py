class DOKClassifier:
    """
    Classifies questions using Webb's Depth of Knowledge (DOK) framework.
    
    Implementation based on:
    - CBSE competency-based assessment guidelines
    - NEP 2020 cognitive depth requirements
    - Webb's DOK specifications for Science and Mathematics
    """
    
    def __init__(self):
        self.scores = {
            1: 5,   # Recall & Reproduction
            2: 10,  # Skills & Concepts  
            3: 15,  # Strategic Thinking
            4: 20   # Extended Thinking
        }
        
        # DOK 1 indicators - RECALL
        self.dok1_keywords = [
            'define', 'recall', 'recognize', 'identify', 'name', 
            'list', 'state', 'what is', 'who is', 'where is', 'when did',
            'label', 'match', 'choose', 'select', 'recite', 'memorize'
        ]
        
        # DOK 2 indicators - SKILLS & CONCEPTS
        self.dok2_keywords = [
            'calculate', 'solve', 'compute', 'apply', 'use formula',
            'find', 'determine', 'show', 'demonstrate', 'illustrate',
            'classify', 'organize', 'estimate', 'convert', 'graph',
            'interpret', 'summarize', 'describe', 'explain why'
        ]
        
        # DOK 3 indicators - STRATEGIC THINKING
        self.dok3_keywords = [
            'analyze', 'investigate', 'examine', 'compare', 'contrast',
            'justify', 'prove', 'verify', 'derive', 'formulate',
            'construct explanation', 'draw conclusions', 'cite evidence',
            'assess', 'critique', 'differentiate', 'infer', 'predict',
            'what if', 'how would', 'develop a logical argument'
        ]
        
        # DOK 4 indicators - EXTENDED THINKING
        self.dok4_keywords = [
            'design', 'develop', 'create', 'synthesize', 'compose',
            'plan', 'conduct experiment', 'research', 'investigate over time',
            'apply concepts to real world', 'connect multiple concepts',
            'formulate hypothesis', 'gather information', 'critique design'
        ]
        
        # Multi-step indicators (usually DOK 3+)
        self.multi_step_phrases = [
            'first', 'then', 'finally', 'next',
            'part a', 'part b', 'subsequently',
            'given that', 'if', 'assuming'
        ]
        
        # Complexity indicators
        self.complexity_markers = {
            'high': ['multiple', 'various', 'several', 'complex', 'intricate'],
            'conceptual': ['relationship', 'connection', 'pattern', 'trend'],
            'reasoning': ['because', 'therefore', 'thus', 'hence', 'reasoning'],
            'real_world': ['real life', 'practical', 'application', 'scenario']
        }
    
    def classify(self, question_data):
        """
        Determine DOK level based on cognitive complexity analysis.
        
        Args:
            question_data: Dictionary containing question information
        
        Returns:
            dict with DOK level, score, description, and reasoning
        """
        question_text = question_data.get('question', '').lower()
        target_diff = question_data.get('target_difficulty', 'Medium')
        question_type = question_data.get('question_type', 'MCQ')
        
        # Multi-signal analysis for DOK determination
        signals = {
            'keyword_level': self._analyze_keywords(question_text),
            'cognitive_depth': self._analyze_cognitive_depth(question_text),
            'multi_step': self._detect_multi_step(question_text),
            'complexity': self._analyze_complexity(question_text),
            'difficulty_alignment': self._align_with_difficulty(target_diff)
        }
        
        # Determine final DOK level
        dok_level = self._determine_dok_level(signals, question_text, target_diff)
        
        # Generate detailed description
        description = self._generate_description(dok_level, signals)
        
        return {
            'level': dok_level,
            'score': self.scores[dok_level],
            'description': description,
            'reasoning': self._explain_classification(dok_level, signals)
        }
    
    def _analyze_keywords(self, text):
        """Analyze which DOK keywords are present."""
        dok_matches = {1: 0, 2: 0, 3: 0, 4: 0}
        
        for keyword in self.dok1_keywords:
            if keyword in text:
                dok_matches[1] += 1
        
        for keyword in self.dok2_keywords:
            if keyword in text:
                dok_matches[2] += 1
        
        for keyword in self.dok3_keywords:
            if keyword in text:
                dok_matches[3] += 1
        
        for keyword in self.dok4_keywords:
            if keyword in text:
                dok_matches[4] += 1
        
        # Return highest matching level
        for level in [4, 3, 2, 1]:
            if dok_matches[level] > 0:
                return level
        
        return 2  # Default to DOK 2 if no keywords found
    
    def _analyze_cognitive_depth(self, text):
        """
        Analyze cognitive depth based on question structure.
        
        DOK 1: Simple recall, one fact
        DOK 2: Use a skill, apply concept
        DOK 3: Requires reasoning across concepts
        DOK 4: Requires synthesis and creation
        """
        depth_score = 1
        
        # Check for reasoning requirements
        if any(marker in text for marker in self.complexity_markers['reasoning']):
            depth_score = max(depth_score, 3)
        
        # Check for conceptual connections
        if any(marker in text for marker in self.complexity_markers['conceptual']):
            depth_score = max(depth_score, 3)
        
        # Check for real-world application
        if any(marker in text for marker in self.complexity_markers['real_world']):
            depth_score = max(depth_score, 3)
        
        # Check for high complexity
        if any(marker in text for marker in self.complexity_markers['high']):
            depth_score = max(depth_score, 2)
        
        return depth_score
    
    def _detect_multi_step(self, text):
        """Detect if question requires multiple steps."""
        multi_step_count = sum(1 for phrase in self.multi_step_phrases if phrase in text)
        
        # Questions with explicit steps are usually DOK 2+
        if multi_step_count >= 2:
            return 3  # Multi-step with reasoning = DOK 3
        elif multi_step_count == 1:
            return 2  # Basic multi-step = DOK 2
        else:
            return 1  # Single step
    
    def _analyze_complexity(self, text):
        """Analyze overall complexity markers."""
        complexity_level = 1
        
        # Long questions often require deeper thinking
        word_count = len(text.split())
        if word_count > 50:
            complexity_level = max(complexity_level, 2)
        if word_count > 80:
            complexity_level = max(complexity_level, 3)
        
        # Questions with conditions/constraints
        if 'if' in text or 'given' in text or 'assuming' in text:
            complexity_level = max(complexity_level, 2)
        
        # Questions requiring explanation
        if 'why' in text or 'how' in text or 'explain' in text:
            complexity_level = max(complexity_level, 2)
        
        # Questions requiring justification
        if 'justify' in text or 'prove' in text or 'verify' in text:
            complexity_level = max(complexity_level, 3)
        
        return complexity_level
    
    def _align_with_difficulty(self, target_diff):
        """
        Align DOK with target difficulty.
        
        General correlation (not strict):
        Easy → DOK 1-2
        Medium → DOK 2-3
        Hard → DOK 3-4
        """
        if target_diff == 'Easy':
            return 1
        elif target_diff == 'Medium':
            return 2
        else:  # Hard
            return 3
    
    def _determine_dok_level(self, signals, text, target_diff):
        """
        Determine final DOK level using all signals.
        
        Decision logic:
        1. Keyword analysis (primary)
        2. Cognitive depth (secondary)
        3. Multi-step detection (modifier)
        4. Complexity (modifier)
        5. Difficulty alignment (validation)
        """
        # Start with keyword-based level
        base_level = signals['keyword_level']
        
        # Adjust based on cognitive depth
        if signals['cognitive_depth'] > base_level:
            base_level = signals['cognitive_depth']
        
        # Multi-step questions are at least DOK 2
        if signals['multi_step'] >= 2:
            base_level = max(base_level, 2)
        
        # Multi-step with reasoning = DOK 3
        if signals['multi_step'] == 3:
            base_level = max(base_level, 3)
        
        # Validate against difficulty
        diff_level = signals['difficulty_alignment']
        
        # Final adjustments
        if target_diff == 'Easy' and base_level > 2:
            base_level = 2  # Cap easy questions at DOK 2
        
        if target_diff == 'Hard' and base_level < 2:
            base_level = 3  # Hard questions should be at least DOK 2, prefer DOK 3
        
        # Ensure level is within bounds
        return max(1, min(4, base_level))
    
    def _generate_description(self, level, signals):
        """Generate human-readable description."""
        descriptions = {
            1: "DOK 1 (Recall)",
            2: "DOK 2 (Skills/Concepts)",
            3: "DOK 3 (Strategic Thinking)",
            4: "DOK 4 (Extended Thinking)"
        }
        
        return descriptions[level]
    
    def _explain_classification(self, level, signals):
        """
        Provide reasoning for the classification.
        
        Returns detailed explanation of why this DOK level was assigned.
        """
        explanations = {
            1: "Question requires basic recall or recognition of facts/definitions",
            2: "Question requires application of skills or conceptual understanding",
            3: "Question requires strategic thinking, analysis, or multi-step reasoning",
            4: "Question requires extended thinking, design, or synthesis"
        }
        
        reasoning = [explanations[level]]
        
        # Add specific signals that contributed
        if signals['keyword_level'] == level:
            reasoning.append(f"Contains DOK {level} keywords")
        
        if signals['multi_step'] >= 2:
            reasoning.append("Requires multiple reasoning steps")
        
        if signals['cognitive_depth'] >= 3:
            reasoning.append("Demonstrates high cognitive depth")
        
        return " | ".join(reasoning)