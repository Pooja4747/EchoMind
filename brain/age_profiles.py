
AGE_PROFILES = {
    "3-6": {
        "name": "Little Explorer",
        "age_group": "3-6",
        "response_style": "Use very simple words and very short sentences.",
        "voice_guidance": True,
        "visual_guidance": True,
        "learning_support": True,
    },

    "7-10": {
        "name": "Young Learner",
        "age_group": "7-10",
        "response_style": "Use simple language, friendly examples and short explanations.",
        "voice_guidance": True,
        "visual_guidance": True,
        "learning_support": True,
    },

    "11-14": {
        "name": "Smart Explorer",
        "age_group": "11-14",
        "response_style": "Use natural conversations and clear explanations.",
        "voice_guidance": True,
        "visual_guidance": True,
        "learning_support": True,
    },

    "15-17": {
        "name": "Teen Assistant",
        "age_group": "15-17",
        "response_style": "Use detailed explanations and support productivity and learning.",
        "voice_guidance": True,
        "visual_guidance": True,
        "learning_support": True,
    },
}


def get_age_profile(age_group):
    """Return the selected age profile."""
    return AGE_PROFILES.get(age_group)
