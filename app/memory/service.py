class MemoryService:

    def __init__(self, repo):

        self.repo = repo

    def load(self, session_id):

        return self.repo.load(session_id)

    def save(self, session_id, memory):

        self.repo.save(session_id, memory)