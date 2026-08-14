class SyllabusGraph:
    """
    Knowledge graph of Class 9-12 syllabus.
    Maps subjects, topics, and concepts with difficulty markers.
    """
    
    def __init__(self):
        self.graph = self._build_graph()
    
    def _build_graph(self):
        """Build complete syllabus graph."""
        return {
            'Physics': {
                'Kinematics': {
                    'class_range': [9, 10, 11, 12],
                    'concepts': ['Displacement', 'Velocity', 'Acceleration', 'Equations of Motion'],
                    'advanced_concepts': ['Calculus-based Kinematics', 'Integration', 'Variable Acceleration'],
                    'difficulty_markers': {
                        'Easy': ['Direct formula application', 'Single equation'],
                        'Medium': ['Multiple equations', 'Two-stage motion'],
                        'Hard': ['Calculus required', 'Variable acceleration', 'Complex constraints']
                    }
                },
                'Newton\'s Laws': {
                    'class_range': [9, 10, 11, 12],
                    'concepts': ['Force', 'Mass', 'Acceleration', 'Free Body Diagrams'],
                    'advanced_concepts': ['Constraint Relations', 'Pulley Systems', 'Friction'],
                    'difficulty_markers': {
                        'Easy': ['Single object', 'Direct F=ma'],
                        'Medium': ['Multiple forces', 'Components'],
                        'Hard': ['Connected systems', 'Constraint equations']
                    }
                },
                'Work & Energy': {
                    'class_range': [9, 10, 11, 12],
                    'concepts': ['Work', 'Kinetic Energy', 'Potential Energy', 'Conservation'],
                    'advanced_concepts': ['Power', 'Variable Forces', 'Work-Energy Theorem'],
                    'difficulty_markers': {
                        'Easy': ['Direct W=Fd', 'KE calculation'],
                        'Medium': ['Energy conservation', 'Multiple forms'],
                        'Hard': ['Variable forces', 'Integration for work']
                    }
                },
                'Rotational Motion': {
                    'class_range': [11, 12],
                    'concepts': ['Torque', 'Moment of Inertia', 'Angular Momentum'],
                    'advanced_concepts': ['Rotational Kinematics', 'Conservation of Angular Momentum'],
                    'difficulty_markers': {
                        'Easy': ['Basic torque calculation'],
                        'Medium': ['Rolling motion', 'Angular conservation'],
                        'Hard': ['Rotational dynamics problems']
                    }
                },
                'Thermodynamics': {
                    'class_range': [11, 12],
                    'concepts': ['Laws of Thermodynamics', 'Heat Transfer', 'Specific Heat'],
                    'advanced_concepts': ['Carnot Cycle', 'Entropy', 'Kinetic Theory'],
                    'difficulty_markers': {
                        'Easy': ['Basic heat calculations'],
                        'Medium': ['First law applications'],
                        'Hard': ['Second law problems', 'Cyclic processes']
                    }
                },
                'Electromagnetism': {
                    'class_range': [11, 12],
                    'concepts': ['Coulomb\'s Law', 'Electric Field', 'Magnetic Field'],
                    'advanced_concepts': ['Maxwell\'s Equations', 'EM Waves', 'Induction'],
                    'difficulty_markers': {
                        'Easy': ['Basic field calculations'],
                        'Medium': ['Circuit analysis', 'Magnetic force'],
                        'Hard': ['EM induction', 'Wave propagation']
                    }
                },
                'Optics': {
                    'class_range': [10, 11, 12],
                    'concepts': ['Reflection', 'Refraction', 'Lens Formula'],
                    'advanced_concepts': ['Wave Optics', 'Interference', 'Diffraction'],
                    'difficulty_markers': {
                        'Easy': ['Mirror formula', 'Basic refraction'],
                        'Medium': ['Lens combinations', 'Prism problems'],
                        'Hard': ['Interference patterns', 'Polarization']
                    }
                },
                'Modern Physics': {
                    'class_range': [12],
                    'concepts': ['Photoelectric Effect', 'Atomic Structure', 'Nuclear Physics'],
                    'advanced_concepts': ['Quantum Mechanics', 'Relativity', 'Semiconductors'],
                    'difficulty_markers': {
                        'Easy': ['Photoelectric basics', 'Atomic models'],
                        'Medium': ['Nuclear reactions', 'Radioactivity'],
                        'Hard': ['Quantum theory', 'Relativistic effects']
                    }
                }
            },
            'Mathematics': {
                'Algebra': {
                    'class_range': [9, 10, 11, 12],
                    'concepts': ['Linear Equations', 'Quadratic Equations', 'Polynomials'],
                    'advanced_concepts': ['Complex Numbers', 'Inequalities', 'Sequences & Series'],
                    'difficulty_markers': {
                        'Easy': ['Single variable', 'Direct solution'],
                        'Medium': ['Factorization', 'Discriminant'],
                        'Hard': ['Higher degree', 'Systems of equations']
                    }
                },
                'Calculus': {
                    'class_range': [11, 12],
                    'concepts': ['Limits', 'Derivatives', 'Integration', 'Applications'],
                    'advanced_concepts': ['Definite Integrals', 'Differential Equations', 'Optimization'],
                    'difficulty_markers': {
                        'Easy': ['Basic differentiation', 'Power rule'],
                        'Medium': ['Product/quotient rule', 'Chain rule'],
                        'Hard': ['Integration by parts', 'Optimization problems']
                    }
                },
                'Trigonometry': {
                    'class_range': [10, 11, 12],
                    'concepts': ['Ratios', 'Identities', 'Equations', 'Inverse Functions'],
                    'advanced_concepts': ['Multiple Angles', 'Transformation Formulas'],
                    'difficulty_markers': {
                        'Easy': ['Basic ratios', 'Standard angles'],
                        'Medium': ['Identity proofs', 'Simple equations'],
                        'Hard': ['Multiple angle formulas', 'Complex equations']
                    }
                },
                'Coordinate Geometry': {
                    'class_range': [9, 10, 11, 12],
                    'concepts': ['Lines', 'Circles', 'Parabolas'],
                    'advanced_concepts': ['Ellipse', 'Hyperbola', '3D Geometry'],
                    'difficulty_markers': {
                        'Easy': ['Distance formula', 'Slope calculation'],
                        'Medium': ['Circle equations', 'Conic sections'],
                        'Hard': ['3D geometry', 'Parametric forms']
                    }
                },
                'Probability & Statistics': {
                    'class_range': [11, 12],
                    'concepts': ['Probability Basics', 'Mean, Median, Mode', 'Standard Deviation'],
                    'advanced_concepts': ['Binomial Distribution', 'Normal Distribution', 'Hypothesis Testing'],
                    'difficulty_markers': {
                        'Easy': ['Basic probability', 'Descriptive stats'],
                        'Medium': ['Combinations', 'Variance'],
                        'Hard': ['Probability distributions', 'Statistical inference']
                    }
                },
                'Vectors': {
                    'class_range': [11, 12],
                    'concepts': ['Vector Addition', 'Dot Product', 'Cross Product'],
                    'advanced_concepts': ['Vector Geometry', '3D Vectors'],
                    'difficulty_markers': {
                        'Easy': ['Basic operations'],
                        'Medium': ['Angle between vectors'],
                        'Hard': ['Vector geometry applications']
                    }
                },
                'Linear Algebra': {
                    'class_range': [12],
                    'concepts': ['Matrices', 'Determinants'],
                    'advanced_concepts': ['Eigenvalues', 'Linear Transformations'],
                    'difficulty_markers': {
                        'Easy': ['Matrix operations'],
                        'Medium': ['Determinant properties'],
                        'Hard': ['Eigenvalue problems']
                    }
                }
            },
            'Chemistry': {
                'Physical Chemistry': {
                    'class_range': [11, 12],
                    'concepts': ['Atomic Structure', 'Chemical Bonding', 'Thermodynamics'],
                    'advanced_concepts': ['Electrochemistry', 'Chemical Kinetics', 'Solid State'],
                    'difficulty_markers': {
                        'Easy': ['Basic atomic models', 'Bond types'],
                        'Medium': ['Thermodynamic calculations', 'Rate laws'],
                        'Hard': ['Electrochemical cells', 'Quantum chemistry']
                    }
                },
                'Organic Chemistry': {
                    'class_range': [11, 12],
                    'concepts': ['Hydrocarbons', 'Functional Groups', 'Isomerism'],
                    'advanced_concepts': ['Reaction Mechanisms', 'Biomolecules', 'Polymers'],
                    'difficulty_markers': {
                        'Easy': ['Naming compounds', 'Basic reactions'],
                        'Medium': ['Mechanism understanding', 'Synthesis problems'],
                        'Hard': ['Complex mechanisms', 'Spectroscopy']
                    }
                },
                'Inorganic Chemistry': {
                    'class_range': [11, 12],
                    'concepts': ['Periodic Table', 's-Block Elements', 'p-Block Elements'],
                    'advanced_concepts': ['d-Block Elements', 'Coordination Compounds', 'Metallurgy'],
                    'difficulty_markers': {
                        'Easy': ['Periodic trends', 'Basic properties'],
                        'Medium': ['Chemical properties', 'Extraction processes'],
                        'Hard': ['Complex compounds', 'Qualitative analysis']
                    }
                },
                'Environmental Chemistry': {
                    'class_range': [11, 12],
                    'concepts': ['Pollution', 'Green Chemistry', 'Atmospheric Chemistry'],
                    'advanced_concepts': ['Water Treatment', 'Sustainable Chemistry'],
                    'difficulty_markers': {
                        'Easy': ['Pollution types'],
                        'Medium': ['Green chemistry principles'],
                        'Hard': ['Treatment processes']
                    }
                }
            },
            'Biology': {
                'Cell Biology': {
                    'class_range': [11, 12],
                    'concepts': ['Cell Structure', 'Cell Division', 'Biomolecules'],
                    'advanced_concepts': ['Cell Signaling', 'Cancer Biology', 'Stem Cells'],
                    'difficulty_markers': {
                        'Easy': ['Cell organelles', 'Basic mitosis'],
                        'Medium': ['Cell cycle regulation', 'Enzyme kinetics'],
                        'Hard': ['Signal transduction', 'Apoptosis']
                    }
                },
                'Genetics': {
                    'class_range': [11, 12],
                    'concepts': ['Mendelian Inheritance', 'DNA Structure', 'Genetic Code'],
                    'advanced_concepts': ['Molecular Genetics', 'Genetic Engineering', 'Genomics'],
                    'difficulty_markers': {
                        'Easy': ['Basic inheritance', 'DNA basics'],
                        'Medium': ['Pedigree analysis', 'Transcription/translation'],
                        'Hard': ['Genetic disorders', 'Recombinant DNA']
                    }
                },
                'Ecology': {
                    'class_range': [11, 12],
                    'concepts': ['Ecosystems', 'Biodiversity', 'Environmental Issues'],
                    'advanced_concepts': ['Conservation Biology', 'Climate Change', 'Sustainable Development'],
                    'difficulty_markers': {
                        'Easy': ['Food chains', 'Basic conservation'],
                        'Medium': ['Energy flow', 'Population dynamics'],
                        'Hard': ['Ecosystem modeling', 'Climate impact assessment']
                    }
                },
                'Human Physiology': {
                    'class_range': [11, 12],
                    'concepts': ['Digestive System', 'Respiratory System', 'Circulatory System'],
                    'advanced_concepts': ['Neurophysiology', 'Endocrinology', 'Immunology'],
                    'difficulty_markers': {
                        'Easy': ['Organ systems basics'],
                        'Medium': ['Physiological processes', 'Homeostasis'],
                        'Hard': ['Neural signaling', 'Immune responses']
                    }
                },
                'Plant Physiology': {
                    'class_range': [11, 12],
                    'concepts': ['Photosynthesis', 'Plant Hormones', 'Mineral Nutrition'],
                    'advanced_concepts': ['Plant Growth', 'Stress Physiology'],
                    'difficulty_markers': {
                        'Easy': ['Photosynthesis basics'],
                        'Medium': ['Transport in plants'],
                        'Hard': ['Physiological adaptations']
                    }
                }
            },
            'Computer Science': {
                'Programming Fundamentals': {
                    'class_range': [11, 12],
                    'concepts': ['Variables', 'Control Structures', 'Functions'],
                    'advanced_concepts': ['Object-Oriented Programming', 'Data Structures', 'Algorithms'],
                    'difficulty_markers': {
                        'Easy': ['Basic syntax', 'Simple programs'],
                        'Medium': ['Functions', 'Arrays'],
                        'Hard': ['Recursion', 'Complex algorithms']
                    }
                },
                'Data Structures': {
                    'class_range': [12],
                    'concepts': ['Arrays', 'Linked Lists', 'Stacks', 'Queues'],
                    'advanced_concepts': ['Trees', 'Graphs', 'Hash Tables'],
                    'difficulty_markers': {
                        'Easy': ['Array operations'],
                        'Medium': ['Linked list implementation'],
                        'Hard': ['Tree traversals', 'Graph algorithms']
                    }
                },
                'Database Management': {
                    'class_range': [11, 12],
                    'concepts': ['SQL', 'Normalization', 'ER Diagrams'],
                    'advanced_concepts': ['Transactions', 'Indexing', 'NoSQL'],
                    'difficulty_markers': {
                        'Easy': ['Basic queries'],
                        'Medium': ['Joins', 'Normal forms'],
                        'Hard': ['Query optimization', 'ACID properties']
                    }
                },
                'Computer Networks': {
                    'class_range': [12],
                    'concepts': ['Network Topologies', 'OSI Model', 'TCP/IP'],
                    'advanced_concepts': ['Routing Algorithms', 'Network Security', 'Wireless Networks'],
                    'difficulty_markers': {
                        'Easy': ['Basic concepts'],
                        'Medium': ['Protocol understanding'],
                        'Hard': ['Routing protocols', 'Security mechanisms']
                    }
                },
                'Artificial Intelligence': {
                    'class_range': [12],
                    'concepts': ['Search Algorithms', 'Knowledge Representation'],
                    'advanced_concepts': ['Machine Learning', 'Neural Networks', 'Natural Language Processing'],
                    'difficulty_markers': {
                        'Easy': ['Basic search'],
                        'Medium': ['Decision trees'],
                        'Hard': ['Neural networks', 'ML algorithms']
                    }
                }
            },
            'Economics': {
                'Microeconomics': {
                    'class_range': [11, 12],
                    'concepts': ['Demand & Supply', 'Market Structures', 'Consumer Behavior'],
                    'advanced_concepts': ['Game Theory', 'Market Failure', 'Welfare Economics'],
                    'difficulty_markers': {
                        'Easy': ['Basic demand-supply'],
                        'Medium': ['Market equilibrium', 'Cost concepts'],
                        'Hard': ['Oligopoly models', 'Externalities']
                    }
                },
                'Macroeconomics': {
                    'class_range': [11, 12],
                    'concepts': ['National Income', 'Money & Banking', 'Inflation'],
                    'advanced_concepts': ['Fiscal Policy', 'Monetary Policy', 'International Trade'],
                    'difficulty_markers': {
                        'Easy': ['Basic concepts'],
                        'Medium': ['Income calculation', 'Banking functions'],
                        'Hard': ['Policy analysis', 'Trade models']
                    }
                },
                'Indian Economy': {
                    'class_range': [11, 12],
                    'concepts': ['Economic Development', 'Planning', 'Poverty'],
                    'advanced_concepts': ['Economic Reforms', 'Sustainable Development', 'Globalization'],
                    'difficulty_markers': {
                        'Easy': ['Basic indicators'],
                        'Medium': ['Development issues'],
                        'Hard': ['Policy evaluation', 'Reform impacts']
                    }
                },
                'Statistics for Economics': {
                    'class_range': [11],
                    'concepts': ['Data Collection', 'Measures of Central Tendency', 'Correlation'],
                    'advanced_concepts': ['Index Numbers', 'Time Series Analysis'],
                    'difficulty_markers': {
                        'Easy': ['Basic statistics'],
                        'Medium': ['Correlation calculation'],
                        'Hard': ['Index construction', 'Time series']
                    }
                }
            },
            'Accountancy': {
                'Financial Accounting': {
                    'class_range': [11, 12],
                    'concepts': ['Accounting Principles', 'Journal Entries', 'Trial Balance'],
                    'advanced_concepts': ['Final Accounts', 'Accounting Ratios', 'Cash Flow'],
                    'difficulty_markers': {
                        'Easy': ['Basic entries'],
                        'Medium': ['Adjustment entries', 'Trial balance'],
                        'Hard': ['Ratio analysis', 'Cash flow statement']
                    }
                },
                'Cost Accounting': {
                    'class_range': [12],
                    'concepts': ['Cost Concepts', 'Material Costing', 'Labour Costing'],
                    'advanced_concepts': ['Overhead Absorption', 'Budgetary Control', 'Standard Costing'],
                    'difficulty_markers': {
                        'Easy': ['Basic cost concepts'],
                        'Medium': ['Cost sheet preparation'],
                        'Hard': ['Variance analysis', 'Budget preparation']
                    }
                },
                'Management Accounting': {
                    'class_range': [12],
                    'concepts': ['Financial Statement Analysis', 'Fund Flow'],
                    'advanced_concepts': ['Marginal Costing', 'Decision Making', 'Responsibility Accounting'],
                    'difficulty_markers': {
                        'Easy': ['Basic analysis'],
                        'Medium': ['Ratio calculation'],
                        'Hard': ['Decision problems', 'Performance evaluation']
                    }
                }
            },
            'Business Studies': {
                'Principles of Management': {
                    'class_range': [12],
                    'concepts': ['Management Functions', 'Principles', 'Business Environment'],
                    'advanced_concepts': ['Strategic Management', 'Change Management', 'Corporate Governance'],
                    'difficulty_markers': {
                        'Easy': ['Basic functions'],
                        'Medium': ['Principles application'],
                        'Hard': ['Strategy formulation', 'Governance issues']
                    }
                },
                'Marketing Management': {
                    'class_range': [12],
                    'concepts': ['Marketing Mix', 'Product Life Cycle', 'Pricing'],
                    'advanced_concepts': ['Digital Marketing', 'Brand Management', 'Consumer Behavior'],
                    'difficulty_markers': {
                        'Easy': ['4Ps basics'],
                        'Medium': ['Marketing strategies'],
                        'Hard': ['Digital strategies', 'Brand equity']
                    }
                },
                'Financial Management': {
                    'class_range': [12],
                    'concepts': ['Capital Structure', 'Working Capital', 'Investment Decisions'],
                    'advanced_concepts': ['Risk Management', 'International Finance', 'Mergers & Acquisitions'],
                    'difficulty_markers': {
                        'Easy': ['Basic concepts'],
                        'Medium': ['Capital budgeting'],
                        'Hard': ['Risk analysis', 'Valuation']
                    }
                }
            },
            'Political Science': {
                'Political Theory': {
                    'class_range': [11, 12],
                    'concepts': ['Liberty', 'Equality', 'Justice', 'Rights'],
                    'advanced_concepts': ['Citizenship', 'Nationalism', 'Secularism'],
                    'difficulty_markers': {
                        'Easy': ['Basic concepts'],
                        'Medium': ['Concept comparison'],
                        'Hard': ['Theoretical debates', 'Contemporary issues']
                    }
                },
                'Indian Constitution': {
                    'class_range': [11, 12],
                    'concepts': ['Preamble', 'Fundamental Rights', 'Directive Principles'],
                    'advanced_concepts': ['Federalism', 'Judiciary', 'Election Commission'],
                    'difficulty_markers': {
                        'Easy': ['Basic features'],
                        'Medium': ['Rights understanding'],
                        'Hard': ['Constitutional amendments', 'Judicial review']
                    }
                },
                'International Relations': {
                    'class_range': [12],
                    'concepts': ['Cold War', 'Globalization', 'UN System'],
                    'advanced_concepts': ['Contemporary World Politics', 'Security Issues', 'Environmental Politics'],
                    'difficulty_markers': {
                        'Easy': ['Historical events'],
                        'Medium': ['Current affairs'],
                        'Hard': ['Geopolitical analysis', 'Policy evaluation']
                    }
                }
            },
            'Geography': {
                'Physical Geography': {
                    'class_range': [11],
                    'concepts': ['Earth Structure', 'Landforms', 'Climate'],
                    'advanced_concepts': ['Oceanography', 'Biogeography', 'Disaster Management'],
                    'difficulty_markers': {
                        'Easy': ['Basic concepts'],
                        'Medium': ['Process understanding'],
                        'Hard': ['Environmental interactions', 'Hazard analysis']
                    }
                },
                'Human Geography': {
                    'class_range': [12],
                    'concepts': ['Population', 'Settlement', 'Economic Activities'],
                    'advanced_concepts': ['Regional Planning', 'Urban Geography', 'Political Geography'],
                    'difficulty_markers': {
                        'Easy': ['Basic patterns'],
                        'Medium': ['Spatial analysis'],
                        'Hard': ['Planning concepts', 'Development models']
                    }
                },
                'Indian Geography': {
                    'class_range': [11, 12],
                    'concepts': ['Physical Features', 'Climate', 'Resources'],
                    'advanced_concepts': ['Agriculture', 'Industry', 'Transport'],
                    'difficulty_markers': {
                        'Easy': ['Location features'],
                        'Medium': ['Resource distribution'],
                        'Hard': ['Regional development', 'Environmental issues']
                    }
                },
                'Practical Geography': {
                    'class_range': [11, 12],
                    'concepts': ['Maps', 'Scale', 'Projections'],
                    'advanced_concepts': ['GIS', 'Remote Sensing', 'Statistical Diagrams'],
                    'difficulty_markers': {
                        'Easy': ['Map reading'],
                        'Medium': ['Scale calculation'],
                        'Hard': ['GIS concepts', 'Data interpretation']
                    }
                }
            },
            'History': {
                'Ancient History': {
                    'class_range': [11],
                    'concepts': ['Indus Valley', 'Vedic Period', 'Mauryan Empire'],
                    'advanced_concepts': ['Gupta Period', 'Cultural Developments', 'Early Medieval'],
                    'difficulty_markers': {
                        'Easy': ['Chronology'],
                        'Medium': ['Civilization features'],
                        'Hard': ['Comparative analysis', 'Cultural synthesis']
                    }
                },
                'Medieval History': {
                    'class_range': [11],
                    'concepts': ['Delhi Sultanate', 'Mughal Empire', 'Regional Kingdoms'],
                    'advanced_concepts': ['Cultural Synthesis', 'Administrative Systems', 'Economic Conditions'],
                    'difficulty_markers': {
                        'Easy': ['Major dynasties'],
                        'Medium': ['Administrative features'],
                        'Hard': ['Cultural interactions', 'Economic patterns']
                    }
                },
                'Modern History': {
                    'class_range': [12],
                    'concepts': ['Colonialism', 'National Movement', 'Independence'],
                    'advanced_concepts': ['Social Reforms', 'Economic Impact', 'Partition'],
                    'difficulty_markers': {
                        'Easy': ['Major events'],
                        'Medium': ['Movement phases'],
                        'Hard': ['Cause-effect analysis', 'Historiography']
                    }
                },
                'World History': {
                    'class_range': [12],
                    'concepts': ['Industrial Revolution', 'World Wars', 'Cold War'],
                    'advanced_concepts': ['Decolonization', 'Globalization', 'Contemporary Issues'],
                    'difficulty_markers': {
                        'Easy': ['Major events'],
                        'Medium': ['Process understanding'],
                        'Hard': ['Comparative analysis', 'Global trends']
                    }
                }
            },
            'Psychology': {
                'Introduction to Psychology': {
                    'class_range': [11],
                    'concepts': ['What is Psychology', 'Methods', 'Biological Basis'],
                    'advanced_concepts': ['Schools of Thought', 'Research Methods', 'Ethics'],
                    'difficulty_markers': {
                        'Easy': ['Basic concepts'],
                        'Medium': ['Method understanding'],
                        'Hard': ['Theoretical perspectives', 'Research design']
                    }
                },
                'Human Development': {
                    'class_range': [11],
                    'concepts': ['Stages', 'Theories', 'Adolescence'],
                    'advanced_concepts': ['Lifespan Development', 'Challenges', 'Positive Psychology'],
                    'difficulty_markers': {
                        'Easy': ['Developmental stages'],
                        'Medium': ['Theoretical application'],
                        'Hard': ['Contemporary issues', 'Interventions']
                    }
                },
                'Social Psychology': {
                    'class_range': [12],
                    'concepts': ['Attitudes', 'Prejudice', 'Group Dynamics'],
                    'advanced_concepts': ['Prosocial Behavior', 'Aggression', 'Applied Social Psychology'],
                    'difficulty_markers': {
                        'Easy': ['Basic concepts'],
                        'Medium': ['Social processes'],
                        'Hard': ['Experimental studies', 'Applications']
                    }
                },
                'Psychological Disorders': {
                    'class_range': [12],
                    'concepts': ['Classification', 'Anxiety Disorders', 'Mood Disorders'],
                    'advanced_concepts': ['Schizophrenia', 'Therapeutic Approaches', 'Community Mental Health'],
                    'difficulty_markers': {
                        'Easy': ['Basic disorders'],
                        'Medium': ['Symptom identification'],
                        'Hard': ['Etiology', 'Treatment approaches']
                    }
                }
            },
            'Sociology': {
                'Introducing Sociology': {
                    'class_range': [11],
                    'concepts': ['Sociology as Science', 'Social Structure', 'Socialization'],
                    'advanced_concepts': ['Theoretical Perspectives', 'Research Methods', 'Social Change'],
                    'difficulty_markers': {
                        'Easy': ['Basic concepts'],
                        'Medium': ['Theoretical understanding'],
                        'Hard': ['Methodological issues', 'Change processes']
                    }
                },
                'Indian Society': {
                    'class_range': [12],
                    'concepts': ['Social Institutions', 'Caste System', 'Tribal Communities'],
                    'advanced_concepts': ['Social Movements', 'Challenges', 'Globalization Impact'],
                    'difficulty_markers': {
                        'Easy': ['Institution features'],
                        'Medium': ['Social issues'],
                        'Hard': ['Movement analysis', 'Global-local interactions']
                    }
                },
                'Social Change': {
                    'class_range': [12],
                    'concepts': ['Development', 'Globalization', 'Social Movements'],
                    'advanced_concepts': ['Environment & Society', 'Media & Society', 'Future Trends'],
                    'difficulty_markers': {
                        'Easy': ['Change processes'],
                        'Medium': ['Impact analysis'],
                        'Hard': ['Future projections', 'Policy implications']
                    }
                }
            },
            'Legal Studies': {
                'Introduction to Law': {
                    'class_range': [11, 12],
                    'concepts': ['Nature of Law', 'Sources', 'Legal Systems'],
                    'advanced_concepts': ['Jurisprudence', 'Comparative Law', 'Legal Reasoning'],
                    'difficulty_markers': {
                        'Easy': ['Basic concepts'],
                        'Medium': ['Legal principles'],
                        'Hard': ['Theoretical debates', 'Case analysis']
                    }
                },
                'Constitutional Law': {
                    'class_range': [11, 12],
                    'concepts': ['Fundamental Rights', 'Directive Principles', 'Judicial Review'],
                    'advanced_concepts': ['Federalism', 'Emergency Provisions', 'Amendment Process'],
                    'difficulty_markers': {
                        'Easy': ['Basic rights'],
                        'Medium': ['Constitutional provisions'],
                        'Hard': ['Landmark cases', 'Constitutional interpretation']
                    }
                },
                'Criminal Law': {
                    'class_range': [12],
                    'concepts': ['IPC Basics', 'General Exceptions', 'Punishments'],
                    'advanced_concepts': ['Criminal Procedure', 'Evidence Law', 'Juvenile Justice'],
                    'difficulty_markers': {
                        'Easy': ['Basic offenses'],
                        'Medium': ['Legal provisions'],
                        'Hard': ['Procedure understanding', 'Evidence rules']
                    }
                },
                'Civil Law': {
                    'class_range': [12],
                    'concepts': ['Contract Law', 'Tort Law', 'Property Law'],
                    'advanced_concepts': ['Family Law', 'Consumer Law', 'Arbitration'],
                    'difficulty_markers': {
                        'Easy': ['Basic principles'],
                        'Medium': ['Contract elements'],
                        'Hard': ['Legal remedies', 'Dispute resolution']
                    }
                }
            },
            'Engineering Drawing': {
                'Basic Drawing': {
                    'class_range': [11, 12],
                    'concepts': ['Lines', 'Lettering', 'Dimensioning'],
                    'advanced_concepts': ['Scales', 'Geometric Construction'],
                    'difficulty_markers': {
                        'Easy': ['Basic drawing'],
                        'Medium': ['Precision drawing'],
                        'Hard': ['Complex constructions']
                    }
                },
                'Projection': {
                    'class_range': [11, 12],
                    'concepts': ['Orthographic Projection', 'Isometric Projection'],
                    'advanced_concepts': ['Perspective Drawing', 'Development of Surfaces'],
                    'difficulty_markers': {
                        'Easy': ['Basic projections'],
                        'Medium': ['Multi-view drawing'],
                        'Hard': ['Surface development', 'Perspective views']
                    }
                },
                'Machine Drawing': {
                    'class_range': [12],
                    'concepts': ['Sectional Views', 'Fasteners', 'Assembly Drawing'],
                    'advanced_concepts': ['Tolerance', 'Surface Finish', 'Production Drawing'],
                    'difficulty_markers': {
                        'Easy': ['Basic sections'],
                        'Medium': ['Fastener drawing'],
                        'Hard': ['Assembly drawing', 'Tolerance specification']
                    }
                }
            },
            'Environmental Science': {
                'Ecosystems': {
                    'class_range': [11, 12],
                    'concepts': ['Structure', 'Energy Flow', 'Nutrient Cycling'],
                    'advanced_concepts': ['Biodiversity', 'Conservation', 'Restoration Ecology'],
                    'difficulty_markers': {
                        'Easy': ['Basic concepts'],
                        'Medium': ['Ecological processes'],
                        'Hard': ['Conservation strategies', 'Restoration techniques']
                    }
                },
                'Pollution': {
                    'class_range': [11, 12],
                    'concepts': ['Air Pollution', 'Water Pollution', 'Soil Pollution'],
                    'advanced_concepts': ['Noise Pollution', 'Radioactive Pollution', 'Pollution Control'],
                    'difficulty_markers': {
                        'Easy': ['Pollution types'],
                        'Medium': ['Sources & effects'],
                        'Hard': ['Control technologies', 'Policy measures']
                    }
                },
                'Natural Resources': {
                    'class_range': [11, 12],
                    'concepts': ['Forest Resources', 'Water Resources', 'Mineral Resources'],
                    'advanced_concepts': ['Energy Resources', 'Sustainable Use', 'Resource Management'],
                    'difficulty_markers': {
                        'Easy': ['Resource types'],
                        'Medium': ['Resource distribution'],
                        'Hard': ['Management strategies', 'Sustainable development']
                    }
                },
                'Environmental Issues': {
                    'class_range': [11, 12],
                    'concepts': ['Climate Change', 'Ozone Depletion', 'Waste Management'],
                    'advanced_concepts': ['Environmental Laws', 'International Agreements', 'Sustainable Development'],
                    'difficulty_markers': {
                        'Easy': ['Basic issues'],
                        'Medium': ['Cause & effect'],
                        'Hard': ['Policy analysis', 'Global cooperation']
                    }
                }
            },
            'Physical Education': {
                'Sports Training': {
                    'class_range': [11, 12],
                    'concepts': ['Training Principles', 'Methods', 'Planning'],
                    'advanced_concepts': ['Periodization', 'Recovery', 'Sports Psychology'],
                    'difficulty_markers': {
                        'Easy': ['Basic principles'],
                        'Medium': ['Training methods'],
                        'Hard': ['Periodization planning', 'Psychological preparation']
                    }
                },
                'Sports Nutrition': {
                    'class_range': [11, 12],
                    'concepts': ['Nutrients', 'Diet Planning', 'Hydration'],
                    'advanced_concepts': ['Supplements', 'Weight Management', 'Sports Specific Nutrition'],
                    'difficulty_markers': {
                        'Easy': ['Basic nutrients'],
                        'Medium': ['Diet planning'],
                        'Hard': ['Specialized nutrition', 'Performance enhancement']
                    }
                },
                'Sports Medicine': {
                    'class_range': [11, 12],
                    'concepts': ['Injuries', 'First Aid', 'Prevention'],
                    'advanced_concepts': ['Rehabilitation', 'Therapeutic Modalities', 'Sports Physiology'],
                    'difficulty_markers': {
                        'Easy': ['Common injuries'],
                        'Medium': ['First aid procedures'],
                        'Hard': ['Rehabilitation protocols', 'Physiological adaptations']
                    }
                },
                'Sports Management': {
                    'class_range': [12],
                    'concepts': ['Event Management', 'Facility Management', 'Sports Marketing'],
                    'advanced_concepts': ['Sports Law', 'Ethics in Sports', 'Career Opportunities'],
                    'difficulty_markers': {
                        'Easy': ['Management basics'],
                        'Medium': ['Event planning'],
                        'Hard': ['Legal aspects', 'Ethical issues']
                    }
                }
            },
            'Entrepreneurship': {
                'Entrepreneurial Journey': {
                    'class_range': [11, 12],
                    'concepts': ['Entrepreneur Characteristics', 'Opportunity Recognition', 'Business Ideas'],
                    'advanced_concepts': ['Innovation', 'Risk Management', 'Business Planning'],
                    'difficulty_markers': {
                        'Easy': ['Basic concepts'],
                        'Medium': ['Opportunity analysis'],
                        'Hard': ['Business plan development', 'Risk assessment']
                    }
                },
                'Business Planning': {
                    'class_range': [12],
                    'concepts': ['Market Research', 'Financial Planning', 'Marketing Plan'],
                    'advanced_concepts': ['Operations Plan', 'Growth Strategies', 'Exit Strategies'],
                    'difficulty_markers': {
                        'Easy': ['Plan components'],
                        'Medium': ['Financial projections'],
                        'Hard': ['Strategic planning', 'Growth management']
                    }
                },
                'Resource Mobilization': {
                    'class_range': [12],
                    'concepts': ['Sources of Finance', 'Human Resources', 'Physical Resources'],
                    'advanced_concepts': ['Venture Capital', 'Angel Investors', 'Crowdfunding'],
                    'difficulty_markers': {
                        'Easy': ['Resource types'],
                        'Medium': ['Funding sources'],
                        'Hard': ['Investment pitching', 'Funding strategies']
                    }
                }
            },
            'Fine Arts': {
                'Visual Arts': {
                    'class_range': [11, 12],
                    'concepts': ['Drawing', 'Painting', 'Composition'],
                    'advanced_concepts': ['Color Theory', 'Perspective', 'Art History'],
                    'difficulty_markers': {
                        'Easy': ['Basic techniques'],
                        'Medium': ['Composition skills'],
                        'Hard': ['Artistic expression', 'Historical context']
                    }
                },
                'Applied Arts': {
                    'class_range': [11, 12],
                    'concepts': ['Design Principles', 'Typography', 'Layout'],
                    'advanced_concepts': ['Advertising Design', 'Packaging Design', 'Digital Design'],
                    'difficulty_markers': {
                        'Easy': ['Basic design'],
                        'Medium': ['Design applications'],
                        'Hard': ['Commercial design', 'Digital techniques']
                    }
                },
                'Art History': {
                    'class_range': [11, 12],
                    'concepts': ['Indian Art', 'Western Art', 'Folk Art'],
                    'advanced_concepts': ['Modern Art', 'Contemporary Art', 'Art Criticism'],
                    'difficulty_markers': {
                        'Easy': ['Art periods'],
                        'Medium': ['Artistic styles'],
                        'Hard': ['Critical analysis', 'Art movements']
                    }
                }
            },
            'Home Science': {
                'Human Development': {
                    'class_range': [11, 12],
                    'concepts': ['Child Development', 'Adolescence', 'Family Studies'],
                    'advanced_concepts': ['Gerontology', 'Special Needs', 'Family Counseling'],
                    'difficulty_markers': {
                        'Easy': ['Developmental stages'],
                        'Medium': ['Family dynamics'],
                        'Hard': ['Intervention strategies', 'Counseling techniques']
                    }
                },
                'Nutrition': {
                    'class_range': [11, 12],
                    'concepts': ['Food Groups', 'Meal Planning', 'Food Preservation'],
                    'advanced_concepts': ['Therapeutic Nutrition', 'Community Nutrition', 'Food Safety'],
                    'difficulty_markers': {
                        'Easy': ['Basic nutrition'],
                        'Medium': ['Diet planning'],
                        'Hard': ['Therapeutic diets', 'Public health nutrition']
                    }
                },
                'Textiles': {
                    'class_range': [11, 12],
                    'concepts': ['Fiber Types', 'Fabric Construction', 'Dyeing & Printing'],
                    'advanced_concepts': ['Textile Testing', 'Fashion Design', 'Apparel Production'],
                    'difficulty_markers': {
                        'Easy': ['Basic textiles'],
                        'Medium': ['Fabric types'],
                        'Hard': ['Fashion design', 'Production processes']
                    }
                }
            },
            # Additional subjects for specialized fields
            'Aptitude & Reasoning': {
                'Quantitative Aptitude': {
                    'class_range': [9, 10, 11, 12],
                    'concepts': ['Number Systems', 'Percentage', 'Ratio & Proportion'],
                    'advanced_concepts': ['Time & Work', 'Profit & Loss', 'Data Interpretation'],
                    'difficulty_markers': {
                        'Easy': ['Basic calculations'],
                        'Medium': ['Problem solving'],
                        'Hard': ['Complex problems', 'Data analysis']
                    }
                },
                'Logical Reasoning': {
                    'class_range': [9, 10, 11, 12],
                    'concepts': ['Series', 'Analogy', 'Classification'],
                    'advanced_concepts': ['Syllogism', 'Logical Puzzles', 'Critical Reasoning'],
                    'difficulty_markers': {
                        'Easy': ['Pattern recognition'],
                        'Medium': ['Logical deduction'],
                        'Hard': ['Complex puzzles', 'Argument analysis']
                    }
                },
                'Verbal Ability': {
                    'class_range': [9, 10, 11, 12],
                    'concepts': ['Vocabulary', 'Grammar', 'Reading Comprehension'],
                    'advanced_concepts': ['Para Jumbles', 'Critical Reasoning', 'Verbal Logic'],
                    'difficulty_markers': {
                        'Easy': ['Basic grammar'],
                        'Medium': ['Comprehension'],
                        'Hard': ['Advanced reasoning', 'Critical analysis']
                    }
                }
            },
            'General Knowledge': {
                'Current Affairs': {
                    'class_range': [9, 10, 11, 12],
                    'concepts': ['National Events', 'International Events', 'Sports'],
                    'advanced_concepts': ['Government Schemes', 'Economic Developments', 'Science & Technology'],
                    'difficulty_markers': {
                        'Easy': ['Major events'],
                        'Medium': ['Policy understanding'],
                        'Hard': ['Analysis & implications']
                    }
                },
                'Static GK': {
                    'class_range': [9, 10, 11, 12],
                    'concepts': ['History', 'Geography', 'Polity'],
                    'advanced_concepts': ['Awards', 'Books & Authors', 'Important Dates'],
                    'difficulty_markers': {
                        'Easy': ['Basic facts'],
                        'Medium': ['Detailed knowledge'],
                        'Hard': ['Interconnections', 'Significance']
                    }
                }
            }
        }
    
    def get_topic_info(self, subject, topic, class_level):
        """
        Retrieve topic information from graph.
        
        Returns:
            Dictionary with concepts and difficulty markers
        """
        try:
            topic_data = self.graph[subject][topic]
            
            # Determine if advanced concepts apply
            class_num = int(class_level)
            if class_num >= 11:
                all_concepts = topic_data['concepts'] + topic_data.get('advanced_concepts', [])
            else:
                all_concepts = topic_data['concepts']
            
            return {
                'concepts': all_concepts,
                'difficulty_markers': topic_data.get('difficulty_markers', {}),
                'class_range': topic_data.get('class_range', [9, 10, 11, 12])
            }
        except KeyError:
            # Fallback for unknown topics
            return {
                'concepts': [topic],
                'difficulty_markers': {},
                'class_range': [9, 10, 11, 12]
            }