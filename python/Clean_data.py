import pandas as pd

# Load raw data
df = pd.read_csv('/Users/shantanubhambore/Downloads/code/Mental health analysis/data/survey.csv')

# Rename columns
df.columns = [
    'self_employed', 'num_employees', 'tech_company', 'tech_role',
    'mental_health_benefits', 'know_coverage_options', 'employer_discussed_mh',
    'employer_mh_resources', 'anonymity_protected', 'medical_leave_ease',
    'mh_discuss_negative', 'ph_discuss_negative', 'comfortable_coworkers',
    'comfortable_supervisor', 'employer_mh_seriously', 'observed_negative_consequences',
    'medical_coverage', 'know_local_resources', 'reveal_clients', 'reveal_clients_impact',
    'reveal_coworkers', 'reveal_coworkers_impact', 'productivity_affected',
    'productivity_percentage', 'prev_employers', 'prev_mh_benefits', 'prev_knew_options',
    'prev_discussed_mh', 'prev_mh_resources', 'prev_anonymity', 'prev_discuss_negative',
    'prev_ph_discuss_negative', 'prev_comfortable_coworkers', 'prev_comfortable_supervisor',
    'prev_mh_seriously', 'prev_observed_negative', 'ph_mention_interview',
    'ph_mention_interview_why', 'mh_mention_interview', 'mh_mention_interview_why',
    'mh_hurt_career', 'mh_viewed_negatively', 'mh_share_friends_family',
    'bad_response_observed', 'others_mh_less_likely_reveal', 'family_history',
    'past_disorder', 'current_disorder', 'conditions_diagnosed', 'conditions_believed',
    'diagnosed_by_professional', 'conditions_professional', 'sought_treatment',
    'work_interference_treated', 'work_interference_untreated', 'age', 'gender',
    'country_live', 'us_state_live', 'country_work', 'us_state_work',
    'work_position', 'work_remotely'
]

# Drop irrelevant or too-messy columns
df.drop(columns=[
    'us_state_live', 'us_state_work', 'work_position',
    'ph_mention_interview_why', 'mh_mention_interview_why',
    'productivity_percentage', 'conditions_diagnosed', 'conditions_believed',
    'conditions_professional', 'others_mh_less_likely_reveal'
], inplace=True)

# Clean gender
def clean_gender(g):
    g = str(g).strip().lower()
    if g in ['male', 'm', 'man', 'cis male', 'cis man', 'male (cis)', 'mail', 'malr', 'msle']:
        return 'Male'
    elif g in ['female', 'f', 'woman', 'cis female', 'cis woman', 'female (cis)', 'femake', 'femail']:
        return 'Female'
    else:
        return 'Other'

df['gender'] = df['gender'].apply(clean_gender)

# Clean age — remove unrealistic values
df['age'] = df['age'].apply(lambda x: x if 18 <= x <= 75 else None)

# Save cleaned data
df.to_csv('/Users/shantanubhambore/Downloads/code/Mental health analysis/data/mental_health_cleaned.csv', index=False)

print(df.shape)
print(df['gender'].value_counts())
print("Saved successfully")