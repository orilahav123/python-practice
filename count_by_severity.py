def count_by_severity(bugs):
    counts ={}
    for bug in bugs:
        severity = bug["severity"]
        if severity in counts: 
            counts[severity] = counts[severity] + 1
        else:
            counts[severity] = 1
    return counts
            
bugs = [
    {"title": "Double click shows missing name", "severity": "high"},
    {"title": "Login button not working", "severity": "high"},
    {"title": "Typo on homepage", "severity": "low"},
    {"title": "Wrong total in cart", "severity": "high"},
    {"title": "Logo blurry in dark mode", "severity": "low"},
    {"title": "Search ignores capitals", "severity": "medium"},
]


print(count_by_severity(bugs))
