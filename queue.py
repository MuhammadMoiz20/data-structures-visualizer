
class Queue:
    def __init__(self):
        self.items = []
    
    def enqueue(self, item):
        self.items.append(item)
    
    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        return None
    
    def is_empty(self):
        return len(self.items) == 0
    
    def size(self):
        return len(self.items)

# Backfill update on 2022-03-10 13:14:05
# Authored by backfill-2022.sh
# Backfill update on 2022-03-11 09:31:38
# Authored by backfill-2022.sh
# Backfill update on 2022-03-16 17:42:07
# Authored by backfill-2022.sh
# Backfill update on 2022-04-09 09:35:48
# Authored by backfill-2022.sh
# Backfill update on 2022-04-09 19:32:58
# Authored by backfill-2022.sh
# Backfill update on 2022-04-10 19:24:09
# Authored by backfill-2022.sh
# Backfill update on 2022-04-26 15:51:49
# Authored by backfill-2022.sh
