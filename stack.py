
class Stack:
    def __init__(self):
        self.items = []
    
    def push(self, item):
        self.items.append(item)
    
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None
    
    def is_empty(self):
        return len(self.items) == 0
    
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None

# Backfill update on 2022-04-09 14:53:40
# Authored by backfill-2022.sh
# Backfill update on 2022-04-09 15:37:35
# Authored by backfill-2022.sh
# Backfill update on 2022-04-09 19:33:49
# Authored by backfill-2022.sh
# Backfill update on 2022-04-11 14:48:27
# Authored by backfill-2022.sh
# Backfill update on 2022-04-12 11:11:25
# Authored by backfill-2022.sh
# Backfill update on 2022-04-12 16:59:12
# Authored by backfill-2022.sh
# Backfill update on 2022-04-12 18:52:29
# Authored by backfill-2022.sh
# Backfill update on 2022-04-12 20:53:40
# Authored by backfill-2022.sh
# Backfill update on 2022-04-13 16:03:10
# Authored by backfill-2022.sh
# Backfill update on 2022-04-13 17:38:47
# Authored by backfill-2022.sh
# Backfill update on 2022-05-01 13:53:56
# Authored by backfill-2022.sh
