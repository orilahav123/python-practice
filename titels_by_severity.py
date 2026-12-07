def titels_by_severity(bugs):
    counts = {}
    for bug in bugs:
        severity = bug["severity"]
        title = bug["title"]
        if severity in counts:
            counts[severity].append(title)
        else:
            counts[severity] =[title]
    return counts
          
           
bugs = [
    {"title": "Double click shows missing name", "severity": "high"},
    {"title": "Login button not working", "severity": "high"},
    {"title": "Typo on homepage", "severity": "low"},
    {"title": "Wrong total in cart", "severity": "high"},
    {"title": "Logo blurry in dark mode", "severity": "low"},
    {"title": "Search ignores capitals", "severity": "medium"},
]
    
print(titels_by_severity(bugs))