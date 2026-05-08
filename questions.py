QUESTIONS = [
    {
        "text": "If you're in a group and you disagree with the plan, what do you usually do?",
        "options": [
            ("Say what worries you before everyone moves on.", {"decisiveness": 3, "social_style": 1}, ["controlled_directness"]),
            ("Ask a few questions so people notice the problem themselves.", {"analytical": 3, "social_style": 1}, ["social_monitoring", "certainty_seeking"]),
            ("Go along for now, but quietly prepare a backup plan.", {"adaptability": 2, "analytical": 2}, ["contingency_planning", "conflict_delay"]),
            ("Stay quiet because the argument does not feel worth it.", {"social_style": -1, "emotional_intensity": 2}, ["conflict_delay", "quiet_withdrawal"]),
        ],
    },
    {
        "text": "After a conversation that did not go well, what happens next?",
        "options": [
            ("You replay it and think of better things you could have said.", {"analytical": 2, "emotional_intensity": 2}, ["internal_processing", "emotional_carryover"]),
            ("You message the person to clear it up quickly.", {"decisiveness": 2, "emotional_expression": 2}, ["repair_urgency", "reassurance_seeking"]),
            ("You let it sit until the mood cools down.", {"adaptability": 2, "emotional_expression": -1}, ["conflict_delay", "late_expression"]),
            ("You move on outwardly, but it stays in your head.", {"emotional_intensity": 3, "emotional_expression": -1}, ["emotional_masking", "emotional_carryover"]),
        ],
    },
    {
        "text": "If something bothers you, what's your first instinct?",
        "options": [
            ("Say it directly before it turns into resentment.", {"decisiveness": 3, "emotional_expression": 2}, ["controlled_directness", "repair_urgency"]),
            ("Figure out whether it is actually worth bringing up.", {"analytical": 3, "emotional_intensity": 1}, ["internal_processing", "certainty_seeking"]),
            ("Distract yourself and see if the feeling passes.", {"adaptability": 2, "emotional_expression": -1}, ["emotional_masking", "conflict_delay"]),
            ("Act normal, but become a little more distant.", {"emotional_intensity": 2, "social_style": -1}, ["quiet_withdrawal", "emotional_masking"]),
        ],
    },
    {
        "text": "When someone is upset with you, how do you react?",
        "options": [
            ("Ask what happened and try to fix it right away.", {"decisiveness": 2, "social_style": 2}, ["repair_urgency", "reassurance_seeking"]),
            ("Stay calm and break down what seems fair or unfair.", {"analytical": 3, "emotional_expression": -1}, ["controlled_directness", "emotional_masking"]),
            ("Give them space, then come back when things feel calmer.", {"adaptability": 2, "emotional_intensity": 1}, ["conflict_delay", "late_expression"]),
            ("Feel tense, but wait for them to make the first move.", {"emotional_intensity": 3, "social_style": -1}, ["reassurance_seeking", "quiet_withdrawal"]),
        ],
    },
    {
        "text": "If you feel strongly about something but it is risky to say, what do you do?",
        "options": [
            ("Say it anyway, but try to keep your tone controlled.", {"decisiveness": 3, "emotional_expression": 2}, ["controlled_directness", "emotional_masking"]),
            ("Test the room first before saying the real point.", {"analytical": 2, "social_style": 2}, ["social_monitoring", "certainty_seeking"]),
            ("Save it for a one-on-one conversation later.", {"social_style": 1, "emotional_intensity": 2}, ["late_expression", "conflict_delay"]),
            ("Keep it to yourself and adjust your choices quietly.", {"emotional_intensity": 2, "emotional_expression": -1, "adaptability": 1}, ["quiet_withdrawal", "emotional_masking"]),
        ],
    },
    {
        "text": "When plans suddenly change, what's your reaction?",
        "options": [
            ("Pick the next best option and keep moving.", {"decisiveness": 3, "adaptability": 2}, ["adaptive_pivoting"]),
            ("Pause to understand what changed before acting.", {"analytical": 3, "adaptability": 1}, ["certainty_seeking", "internal_processing"]),
            ("Feel annoyed at first, then adjust once you have to.", {"emotional_intensity": 2, "adaptability": 1}, ["adaptive_pivoting", "emotional_carryover"]),
            ("Try to keep the original plan alive if it still might work.", {"drive": 3, "decisiveness": 1}, ["pressure_persistence", "certainty_seeking"]),
        ],
    },
    {
        "text": "If someone you care about ignores your message, what do you do?",
        "options": [
            ("Check if there is a practical reason before reacting.", {"analytical": 3, "emotional_intensity": 1}, ["certainty_seeking", "internal_processing"]),
            ("Send one more message to make sure things are okay.", {"emotional_expression": 2, "emotional_intensity": 2}, ["reassurance_seeking", "repair_urgency"]),
            ("Leave it alone, but notice your mood changing.", {"emotional_intensity": 3, "emotional_expression": -1}, ["emotional_carryover", "emotional_masking"]),
            ("Decide not to chase and put your attention elsewhere.", {"decisiveness": 2, "adaptability": 2}, ["quiet_withdrawal", "adaptive_pivoting"]),
        ],
    },
    {
        "text": "A deadline is close and your first approach is not working. What do you do?",
        "options": [
            ("Drop the broken approach and switch fast.", {"decisiveness": 3, "adaptability": 2}, ["adaptive_pivoting"]),
            ("Find the exact part that is failing and fix that.", {"analytical": 3, "drive": 1}, ["certainty_seeking", "pressure_persistence"]),
            ("Ask someone sharp to look at it with you.", {"social_style": 2, "adaptability": 1}, ["social_monitoring", "adaptive_pivoting"]),
            ("Push harder because changing direction now feels risky.", {"drive": 3, "emotional_intensity": 1}, ["pressure_persistence", "certainty_seeking"]),
        ],
    },
]
