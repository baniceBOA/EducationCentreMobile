import re

def parse_markdown(text: str) -> str:
    """Convert standard Markdown to Kivy markup tags."""
    if not text:
        return ""
    
    # Bold **text**
    text = re.sub(r'\*\*(.*?)\*\*', r'[b]\1[/b]', text)
    
    # Italic *text*
    text = re.sub(r'\*(.*?)\*', r'[i]\1[/i]', text)
    
    # Headers (multi-line)
    text = re.sub(r'^### (.*)$', r'[size]18dp]\1[/size]', text, flags=re.MULTILINE)
    text = re.sub(r'^## (.*)$', r'[size]24dp]\1[/size]', text, flags=re.MULTILINE)
    text = re.sub(r'^# (.*)$', r'[size]32dp]\1[/size]', text, flags=re.MULTILINE)
    
    # Links [text](url) → [ref=... ] but simple for now
    text = re.sub(r'\[(.*?)\]\((.*?)\)', r'[\1]\2', text)
    
    return text
