def assess_demo_response(answer):
    """A transparent keyword-based demo rubric, NOT a professional certification."""
    text = answer.lower()
    rubric = {
        "accessibility": ["accessibility", "label", "keyboard", "screen reader", "alt"],
        "validation": ["validation", "validate", "required", "input", "error"],
        "security": ["security", "sanitize", "escape", "csrf", "server-side"],
        "testing": ["test", "testing", "edge case"],
    }
    results = []
    score = 0
    for criterion, keywords in rubric.items():
        matched = any(word in text for word in keywords)
        if matched:
            score += 25
        results.append({
            "name": criterion.title(),
            "met": matched,
            "detail": "Relevant concept mentioned" if matched else "Consider adding this to your response",
        })
    return score, results
