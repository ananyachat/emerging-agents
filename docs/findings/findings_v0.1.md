# Career and Individual Profiles

We are using here the first version of our career and individual profiles databases. The details of these profiles are provided in the files [career_knowledgebase.json](../../data/v0.1/career_knowledgebase.json) and [individual_profiles.json](../../data/v0.1/individual_profiles.json), respectively.

For quick look, we list below the titles of all the 10 career options and recent job titles of all the 5 individuals.

**Career Profiles:**

| **CAR-001** | **CAR-002** | **CAR-003** | **CAR-004** | **CAR-005** | **CAR-006** | **CAR-007** | **CAR-008** | **CAR-009** | **CAR-010** |
|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|
| Data Scientist | Machine Learning Engineer | AI Research Scientist | Software Engineer | Product Manager | Management Consultant | Learning and Development Specialist | Cybersecurity Analyst | UX Researcher | Business Development Manager |

**Individual Profiles:**

| **IND-001** | **IND-002** | **IND-003** | **IND-004** | **IND-005** |
|:---|:---|:---|:---|:---|
| Data Analyst, Senior Analyst | Software Engineer | Programme Coordinator | Research Associate | Learning and Development Specialist |

Let us first guess the matching based on these titles.

1. IND-001 is a data analyst. He has past experience as an analyst. The only career title matching is Data Scientist which is CAR-001. However, a Cybersecurity Analyst (CAR-008) or a Machine Learning Engineer (CAR-002) could also match.
2. IND-002 is a Software Engineer. The obvious title-to-title match is CAR-004. However, a Machine Learning Engineer (CAR-002) or a Cybersecurity Analyst (CAR-008) could also be a match.
3. IND-003 is a Programme Coordinator. Looking at the title, the only match seems to be the Management Consultant (CAR-006).
4. IND-004 is a Research associate. There is only one research career profile available by the title AI Research Scientist (CAR-003). However, a Data Scientist (CAR-001) career is also suited for a research oriented mindset. Depending on the individual preferences, field of research, and career profile requirements, Machine Learning Engineer (CAR-002), Software Engineer (CAR-004), Learning and Development Specialist (CAR-007), Cybersecurity Analyst (CAR-008), and UX Researcher (CAR-009) could also be a good fit.
5. IND-005 is a Learning and Development Specialist. This title seems to be too explicit to match any other given career profiles. Probably the only match for this one is the title-to-title match with CAR-007.

Now let us look at the actual scores computed using a scoring algorithm matching all the details of individual profiles with the career profiles.

# Results from matching algorithm

We use a simple word-matching algorithm by counting the common words in the individual profile and the career profile. Detailed algorithm is provided in the file [methodology.md](../methodology/methodology_v0.1.md). Using this methodology and the python script [matching.py](../../agents/matching.py), we generate the following table of scores for each pair of individual profile and career profile.

| Career \ Individual| IND-001 | IND-002 | IND-003 | IND-004 | IND-005 |
|:---:|:---:|:---:|:---:|:---:|:---:|
| CAR-001 | **0.45** | 0.29 | 0.30 | 0.41 | 0.29 |
| CAR-002 | 0.40 | **0.40** | 0.35 | 0.42 | 0.29 |
| CAR-003 | 0.35 | 0.28 | 0.28 | **0.46** | 0.19 |
| CAR-004 | 0.32 | 0.38 | 0.34 | 0.34 | 0.26 |
| CAR-005 | 0.25 | 0.25 | 0.42 | 0.23 | 0.25 |
| CAR-006 | 0.25 | 0.26 | **0.45** | 0.26 | 0.32 |
| CAR-007 | 0.20 | 0.24 | 0.36 | 0.24 | **0.56** |
| CAR-008 | 0.39 | 0.25 | 0.28 | 0.38 | 0.20 |
| CAR-009 | 0.26 | 0.25 | 0.28 | 0.30 | 0.38 |
| CAR-010 | 0.18 | 0.20 | 0.39 | 0.22 | 0.33 |

As per the highest scores displayed above, we have the following map:

| Individual Profile ID | Career Profile ID|
|:---|:---|
| IND-001 | CAR-001 |
| IND-002 | CAR-002 |
| IND-003 | CAR-006 |
| IND-004 | CAR-003 |
| IND-005 | CAR-007 |

The above mapping mostly in sync with the assessments made before based solely on the titles. In fact, we can note here that the alternative options proposed before have just slightly lower scores above as compared to the highest ranked career options. 

In particular, IND-002, a software engineer is mapped to CAR-002, a machine learning engineer, instead of CAR-004, a software engineer. The highest score for CAR-002 in this case is 0.40 and that of our obvious title-to-title match guess is 0.38, the next best score. We'll see in the next section why the algorithm chose CAR-002 over CAR-004 for IND-002.

# Analysing the results

Highlighted below are the key features of IND-002, CAR-002 and CAR-004. We are keeping only those features in the following table that have been used to match the profiles. For example, since the importance scores are not taken into account for the current matching algorithm, we do not mention it.

| IND-002 | CAR-002 | CAR-004 |
|:---|:---|:---|
| BrightPath Digital: Software Engineer. Develops backend services using Python, Works with product and engineering teams, Improved an internal data-processing service. Central Technical University: BTech Computer Science (May 2022). Built a distributed task scheduling prototype. Individual Project: Open-source Task Board - A collaborative task management application. Skills: Python, Java, Software design, Databases, Team collaboration, Problem solving, Adaptability. Awards and Scholarships: Department project award. Current Location: Bengaluru, India. Prefer to have: Team collaboration, Building software products, Flexible working arrangements. Prefer to avoid: Frequent public speaking. Must have: Software development work. Must not have: Routine sales responsibilities. Additional Information: Open to relocating within India. | Machine Learning Engineer. Builds, deploys and maintains software systems using machine-learning models. Develop model-serving systems. Prepare data and model pipelines. Monitor production models. Degree in computing or quantitative discipline. Skills: Python, Software design, Statistics, Databases, Problem solving, Team collaboration, Written communication, Software development experience. Location: India, UK, USA, Singapore. Advantages: Independent work, Team collaboration, Analytical problem solving, Opportunity to build practical systems. Disadvantages: Ongoing maintenance responsibilities. Opinions: Some practitioners enjoy seeing models become working products. | Software Engineer. Designs, implements, tests and maintains software applications. Write and review code, Design software components, Debug applications. Computing education or equivalent preparation. Skills: Programming, Software design, Databases, Python, Problem solving, Team collaboration, Written communication, Software development experience. Locations: India, UK, USA, Singapore. Independent work, Team collaboration, Client interaction. Advantages: Broad range of industries. Disadvantages: Time pressure around releases. Opinions: Some engineers enjoy turning requirements into working systems. |

As we can see, there is not much difference between the two profiles CAR-002 and CAR-004. As per our algorithm,

1. **CAR-002:**
   - 17 words were such that they were favourable to IND-002 and were common with CAR-002.
   - 5 words were such that they were not favourable to IND-002 (for example, "prefer to avoid" and "must not have" fields) and were not present in CAR-002 (a favourable situation for IND-002).
   - Total words in the career profile CAR-002 is 55.
2. **CAR-004:**
   - 14 words were such that they were favourable to IND-002 and were common with CAR-004.
   - 6 words were such that they were not favourable to IND-002 (for example, "prefer to avoid" and "must not have" fields) and were not present in CAR-004 (a favourable situation for IND-002).
   - Total words in the career profile CAR-004 is 53.

## Observations

1. Current matching algorithm might work well for cases where the profiles are simple and obvious to match (like the one we have here) but it does not take care of the layers, complexity and weightage that each individual or a career profile might put on certain features.
2. The matching is performed literally word-to-word. So if there is separate word used by a career profile that carries the same meaning that another word has in an individual profile, then this word would never be taken into account for matching the two profiles. If the word carries high weightage for both the profiles, then this process has a high chance of leading to a mismatch if the layer of giving weightage to the importance scores is added to the algorithm.
3. If an individual wants to avoid certain features of a career or wants to put them as hard constraints, the current algorithm incorporates this by making sure that those keywords (defining the constraints) are not present in the career profile. However, a career profile that does not mention a job feature, does not always imply that the feature is altogether absent in that career. Sometimes such features are implicit and can be inferred only by considering the overall career profile.
4. Current algorithm does not take into consideration the number of years of experience of the individual which usually is one of the critical fields for a career profile.
5. The individual might have a skill at a beginner level but a career profile might need that skill at an expert level. Current algorithm does not take into account the partial match. It will assign the same score to an individual with expert level vs an individual with beginner level.
6. Along with taking into consideration the number of words that are common between the descriptions of the individual profile and career profile, current algorithm also takes into consideration the total number of words in the career profile for normalisation. This might put the preference of one career over another incorrectly if the additional (uncommon) words are not very relevant for choosing the career profile.
