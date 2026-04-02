QUESTIONS = [
    {
        "text": "You have 48 hours to complete a major project, but your approach isn't working. What do you do?",
        "options": [
            ("Scrap it and start fresh with a better method.", {"decisiveness": 3, "adaptability": 2}),
            ("Analyze what's failing and fix it systematically.", {"analytical": 3, "drive": 1}),
            ("Ask a trusted person for perspective before deciding.", {"social_style": 2, "emotional_intensity": 1}),
            ("Push harder on the current approach - pivot only if it fully breaks.", {"drive": 3, "decisiveness": 1}),
        ],
    },
    {
        "text": "A teammate takes credit for your idea in front of everyone. You:",
        "options": [
            ("Correct the record immediately, calmly but clearly.", {"decisiveness": 3, "social_style": 1}),
            ("Stay quiet now, but address it privately later.", {"analytical": 1, "emotional_intensity": 2}),
            ("Let it go - the work matters more than the credit.", {"adaptability": 2, "drive": 2}),
            ("Feel frustrated but don't act, replaying it for days.", {"emotional_intensity": 3, "emotional_expression": -1}),
        ],
    },
    {
        "text": "You're in a group discussion. Everyone agrees on a plan you think is flawed.",
        "options": [
            ("Speak up directly - someone has to.", {"decisiveness": 3, "social_style": 1}),
            ("Ask questions that expose the flaw without accusing anyone.", {"analytical": 3, "social_style": 1}),
            ("Go along but document your concerns in case it fails.", {"adaptability": 2, "analytical": 1}),
            ("Stay silent. It's not worth the friction.", {"social_style": -1, "emotional_intensity": 2}),
        ],
    },
    {
        "text": "When you imagine your life in 5 years, what's clearest?",
        "options": [
            ("A specific goal I'm working toward right now.", {"drive": 3, "decisiveness": 2}),
            ("A feeling or quality of life, not a specific title.", {"emotional_intensity": 2, "adaptability": 1}),
            ("Honestly, I'm still figuring it out.", {"adaptability": 2, "analytical": 1}),
            ("Being around the right people in the right environment.", {"social_style": 3, "emotional_intensity": 1}),
        ],
    },
    {
        "text": "When someone becomes important to you, what changes most?",
        "options": [
            ("I stay mostly the same, just more attentive", {"emotional_intensity": 1}),
            ("I become more protective and involved", {"emotional_intensity": 2, "emotional_expression": 1}),
            ("My decisions start revolving around them", {"emotional_intensity": 3}),
            ("I struggle to balance logic and emotion", {"emotional_intensity": 3, "analytical": 1}),
        ],
    },
    {
        "text": "When something affects you deeply, what's more true?",
        "options": [
            ("I show it clearly", {"emotional_expression": 3, "emotional_intensity": 2}),
            ("I hint at it indirectly", {"emotional_expression": 2, "emotional_intensity": 2}),
            ("I feel it strongly but keep it controlled", {"emotional_intensity": 3, "emotional_expression": 1}),
            ("I suppress it and move on", {"emotional_intensity": 2, "emotional_expression": -1}),
        ],
    },
    {
        "text": "When you get close to someone, you usually:",
        "options": [
            ("Stay consistent and balanced", {"decisiveness": 1, "emotional_intensity": 1}),
            ("Gradually open up", {"emotional_expression": 1, "analytical": 1}),
            ("Get deeply invested quickly", {"emotional_intensity": 3}),
            ("Overthink and pull back", {"analytical": 2, "emotional_intensity": 2}),
        ],
    },
    {
        "text": "You know something isn't logical, but it feels right. You:",
        "options": [
            ("Ignore the feeling", {"analytical": 2}),
            ("Analyze the feeling", {"analytical": 3, "emotional_intensity": 1}),
            ("Follow it anyway", {"emotional_intensity": 3, "decisiveness": 1}),
            ("Stay stuck between both", {"emotional_intensity": 2, "analytical": 2}),
        ],
    },
]
