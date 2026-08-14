from syllabus.syllabus_graph import SyllabusGraph


class ConceptTagger:
    """
    Tags questions with relevant concepts from syllabus graph.
    Counts number of distinct concepts involved.
    """
    
    def __init__(self):
        self.syllabus = SyllabusGraph()
    
    def tag_concepts(self, question_data):
        """
        Identify and count concepts in the question.
        
        Returns:
            dict with concept count and score
        """
        # Extract concepts from question metadata
        subject = question_data.get('subject', '')
        topic = question_data.get('topic', '')
        
        # Get concepts from syllabus
        topic_info = self.syllabus.get_topic_info(subject, topic, question_data.get('class_level', '11'))
        
        concept_count = len(topic_info.get('concepts', [topic]))
        
        # Scoring based on concept count
        if concept_count == 1:
            score = 10
        elif concept_count == 2:
            score = 18
        else:  # 3+
            score = 25
        
        return {
            'concept_count': concept_count,
            'concepts': topic_info.get('concepts', [topic]),
            'score': score,
            'description': f"{concept_count} concept(s): {', '.join(topic_info.get('concepts', [topic]))}"
        }
 