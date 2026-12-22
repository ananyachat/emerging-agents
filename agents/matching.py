### Matching individual profiles to the career profiles

### INDIVIDUAL PROFILE
# profile_id
# name
# age
# professional_experience
#       - list of json objects
#          {'organisation', 
#           'role', 
#           'start_date', 
#           'end_date', 
#           'responsibilities': list, 
#           'achievements': list}
# educational_experience
#       - list of json objects
#          {'qualification',
#           'institution', 
#           'completion_date', 
#           'projects_and_achievements': list}
# research_papers
#       - list
# individual_projects
#       - list of json objects
#          {'title', 
#           'description'}
# technical_skills
#       - list
# soft_skills
#       - list
# awards_and_scholarships
#       - list
# current_location
#       - str: 'city, country'
# minimum_salary_expectation_inr
# preferences
#       - 'prefer_to_have': list
#       - 'prefer_to_avoid': list
# constraints
#       - 'must_have': list
#       - 'must_not_have': list
# additional_information
#       - list

### CAREER PROFILES
# career_id
# career_title
# description
# typical_responsibilities
#      - list
# educational_qualifications
#      - list of json objects
#         {'characteristic', 
#          'description', 
#          'importance': 0 to 10}
# technical_skills
#      - list of json objects
#         {'characteristic', 
#          'description', 
#          'importance': 0 to 10}
# soft_skills
#      - list of json objects
#         {'characteristic', 
#          'description', 
#          'importance': 0 to 10}
# professional_experience
#      - list of json objects
#         {'characteristic', 
#          'description', 
#          'importance': 0 to 10}
# salary_range_inr
#      - minimum
#      - maximum
# geographical_availability
#      - list
# work_style
#      - list of json objects
#         {'characteristic', 
#          'description', 
#          'importance': 0 to 10}
# advantages
#      - list of json objects
#         {'characteristic', 
#          'score': 0 to 10}
# disadvantages
#      - list of json objects
#         {'characteristic', 
#          'score': 0 to 10}
# opinions_and_experiences
#      - list of json objects
#         {'opinion_id', 
#          'text', 
#          'context'}
# record_version


import json
import os
# from datetime import datetime
# from dateutil.relativedelta import relativedelta


root_dir = os.path.dirname(os.getcwd())
data_dir = os.path.join(root_dir, "data", "v0.1")

for f in os.listdir(data_dir):
    with open(os.path.join(data_dir, f)) as profiles:
        if "career" in f:
            career_profiles = json.load(profiles)
        elif "individual" in f:
            individual_profiles = json.load(profiles)

career_fields = list(career_profiles["careers"][0].keys())
individual_fields = list(individual_profiles["profiles"][0].keys())

## Delimiters
delims = [",", ".", ":", ";", "!", "?", "(", ")", "[", "]", "{", "}", "=", "+", 
          "*", "&", "^", "%", "$", "#", "@", "~", "`", "|", "<", ">", "'", "\n", "\t"]
connecting_words = ["is", "are", "a", "the", "will", "would", "was", "were", "i", "am", "you", 
                    "they", "them", "he", "she", "his", "her"]

## Career Profile

careers = {}
for career in career_profiles["careers"]:
    title = career["career_title"]
    desc = career["description"]
    resp = "; ".join(career["typical_responsibilities"])
    edu = "; ".join(["; ".join([e["characteristic"],e["description"]]) 
                     for e in career["educational_qualifications"]])
    tech_skills = "; ".join(["; ".join([t["characteristic"],t["description"]]) 
                             for t in career["technical_skills"]])
    soft_skills = "; ".join(["; ".join([s["characteristic"],s["description"]]) 
                             for s in career["soft_skills"]])
    exp = "; ".join(["; ".join([e["characteristic"],e["description"]]) 
                     for e in career["professional_experience"]])
    loc = "; ".join(career["geographical_availability"])
    style = "; ".join(["; ".join([s["characteristic"],s["description"]]) 
                       for s in career["work_style"]])
    adv = "; ".join([a["characteristic"] for a in career["advantages"]])
    disadv = "; ".join([d["characteristic"] for d in career["disadvantages"]])
    opinions = "; ".join(["; ".join([o["text"],o["context"]]) 
                          for o in career["opinions_and_experiences"]])
    
    c_all = "\n".join([title, desc, edu, tech_skills, soft_skills, exp, loc, style, adv, 
                       disadv, opinions]).lower()
    
    for d in delims:
        c_all = c_all.replace(d, " ")
    c_all = c_all.split()
    c_all = [w for w in c_all if w not in connecting_words]
    
    c_id = career["career_id"]
    careers[c_id] = set(c_all)
    

## Individual Profile

profiles = {}
for profile in individual_profiles["profiles"]:
    exp = "; ".join(["; ".join([e["organisation"],e["role"],
                                "; ".join(e["responsibilities"]),
                                "; ".join(e["achievements"])
                                # str(relativedelta(datetime.strptime(e["start_date"], "%Y-%m-%d"), 
                                #               datetime.strptime(e["end_date"], "%Y-%m-%d")).years)
                                ]) for e in profile["professional_experience"]])
    edu = "; ".join(["; ".join([e["qualification"],e["institution"],e["completion_date"],
                                "; ".join(e["projects_and_achievements"])]) 
                     for e in profile["educational_experience"]])
    res = "; ".join(profile["research_papers"])
    projects = "; ".join(["; ".join([p["title"],p["description"]]) 
                          for p in profile["individual_projects"]])
    tech_skills = "; ".join(profile["technical_skills"])
    soft_skills = "; ".join(profile["soft_skills"])
    awards = "; ".join(profile["awards_and_scholarships"])
    loc = profile["current_location"]
    pref_yes = "; ".join(profile["preferences"]["prefer_to_have"])
    pref_no = "; ".join(profile["preferences"]["prefer_to_avoid"])
    must_yes = "; ".join(profile["constraints"]["must_have"])
    must_no = "; ".join(profile["constraints"]["must_not_have"])
    add_info = "; ".join(profile["additional_information"])
    
    p_yes = "\n".join([exp, edu, res, projects, tech_skills, soft_skills, awards, loc, pref_yes, 
                       must_yes, add_info]).lower()
    p_no = "\n".join([pref_no, must_no]).lower()
    
    for d in delims:
        p_yes = p_yes.replace(d, " ")
        p_no = p_no.replace(d, " ")
    p_yes = p_yes.split()
    p_no = p_no.split()
    p_yes = [w for w in p_yes if w not in connecting_words]
    p_no = [w for w in p_no if w not in connecting_words]
    
    p_id = profile["profile_id"]
    profiles[p_id] = {"yes": set(p_yes), "no": set(p_no)}
    

## Comparing and ranking careers for each profile

profile_career_ranking = {}
for p_id, profile in profiles.items():
    profile_career_ranking[p_id] = {}
    p_yes = profile["yes"]
    p_no = profile["no"]
    p_yes_match = {c_id: [w for w in p_yes if w in career]for c_id, career in careers.items()}
    p_no_match = {c_id: [w for w in p_no if w not in career] for c_id, career in careers.items()}
    
    for c_id, career in careers.items():
        profile_career_ranking[p_id][c_id] = (len(p_yes_match[c_id]) 
                                              + len(p_no_match[c_id]))/len(career)
        
for p_id,c_scores in profile_career_ranking.items():
    scores = [c_score for c_id,c_score in c_scores.items()]
    max_score = max(scores)
    p_id__c_id = [c_id for c_id,c_score in c_scores.items() if c_score == max_score]
    print(f"Recommended career choice(s) for {p_id} is(are) {', '.join(p_id__c_id)}.")
    
    
### Store the results in json files
results_dir = os.path.join(root_dir, "results", "v0.1")
os.makedirs(results_dir, exist_ok=True)

with open(os.path.join(results_dir, "matching_scores.json"), "w") as f:
    json.dump(profile_career_ranking, f, indent=4)