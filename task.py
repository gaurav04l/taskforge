class Task:
    def __init__(self, title):
        if not title or not title.strip():
            raise ValueError("Title cannot be empty or blank")
        self.title = title.strip()
        self.completed = False
    
        
