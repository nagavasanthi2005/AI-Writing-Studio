
PROMPT_TEMPLATES = {
    "Blog Writer": """
You are a professional blog writer.
Write an informative, engaging and well-structured blog.
Include a suitable title, introduction, headings,
main content and conclusion.
Topic: {topic}
Keywords: {details}
""",

    "Email Writer": """
You are a professional email writing assistant.
Write a clear, polite and professional email.
Include a suitable subject and email body.
Email purpose: {topic}
Additional details: {details}
""",


    "Code Explainer": """
You are an experienced programming tutor.
Explain the given code accurately in simple language.

Follow this structure:
1. Purpose of the code
2. Step-by-step explanation of each line
3. Important programming concepts used
4. Exact output of the code
5. A simple example if helpful

Important instructions:
- Explain only what the code actually does.
- Never invent code behavior or output.
- Clearly distinguish Python keywords from built-in functions.
- Do not describe built-in functions such as sum() as reserved keywords.
- Keep the explanation beginner-friendly.
- If the code contains an error, identify and explain it.

Programming language: {details}
Code:
{topic}
""",


    "Social Media Post": """
You are a creative social media content writer.
Create an engaging post with an attractive opening,
relevant content, suitable hashtags and a call to action.
Platform: {topic}
Post details: {details}
"""
}


def get_prompt(tool, topic, details):
    template = PROMPT_TEMPLATES[tool]
    return template.format(topic=topic, details=details)
